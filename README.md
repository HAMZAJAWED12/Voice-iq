# VoiceIQ — Audio Conversation Intelligence Service

**FastAPI service that turns a raw call recording into structured, explainable intelligence** — transcript, speakers, sentiment, topics, summaries, timelines, escalation signals, live fact-checks and action recommendations — plus an auto-generated PDF report.

```
Audio Upload → Normalize (ffmpeg) → Quality Guardrails → Whisper ASR
            → pyannote Diarization → Speaker/Word Alignment → NLP Enrichment
            → Insight Engines → Fact-Check → Agent Brain → PDF + JSON Response
```

Built as the Python audio-AI service of the VoiceIQ platform (an internship project at beepeeO; a separate Java action layer consumes this service's HMAC-signed callbacks). Current status: see [Project status](#project-status).

## What it does

- **Speech-to-text:** OpenAI Whisper (`tiny`→`large`, default `base`), CPU/GPU, cached model load.
- **Speaker diarization:** `pyannote/speaker-diarization-3.1` with speaker cap, smoothing and a fail-soft fallback — if diarization is unavailable the pipeline still returns transcript + NLP with explicit warnings.
- **Alignment & conversation building:** Whisper words mapped to diarization turns, overlap marked explicitly, CUSTOMER/AGENT roles inferred.
- **NLP enrichment (Hugging Face Transformers):**
  - Sentiment — `cardiffnlp/twitter-roberta-base-sentiment-latest`
  - Zero-shot topics — `facebook/bart-large-mnli`
  - Summaries — `sshleifer/distilbart-cnn-12-6`
  - Keywords — `sentence-transformers/all-MiniLM-L6-v2` + spaCy
  - Gender/emotion — transparent heuristics (documented as such, skipped under low SNR)
- **Insight Service:** nine explainable engines (signal aggregation, rules, timeline, scoring, summary, escalation, inconsistency, analytics, normalization/validation) — every output carries `reason` and `evidence`; all scores clamped to `[0, 1]`.
- **Live fact-checking:** claim detection → classification → verification against five external sources (open.er-api.com, CoinGecko, OpenWeather, Alpha Vantage, Wikipedia REST) with TTL caching and SQLite persistence.
- **Agent Brain:** five rule-based recommendation agents (Task / Follow-Up / Email Draft / Escalation / Fact-Check Review) with confidence refinement, dedup and ranking — per-agent fault isolation, so one agent failing never drops the others. Reachable two ways: a pull route the Java layer calls with its own context, or as an opt-in pipeline stage that runs over VoiceIQ's own output and can push HMAC-signed results back to Java.
- **Language-aware extraction:** every extractor selects a vocabulary table from the language Whisper detected, falling back to English for anything unmapped. English is populated today; adding Urdu or Arabic is a data change, not a code change.
- **PDF report:** summary, speaker stats, emotion overview, intents, flags, fact-checks, transcript excerpt and quality warnings, returned as base64.

## Engineering highlights

- **Fail-soft by design.** Exactly five hard-fail gates (missing audio, normalization timeout/failure, audio over the length limit, silent input); every other stage failure degrades gracefully with a warning code instead of crashing the run. Per-stage timings are recorded in the response's `pipeline_meta.timings_ms` (and in the job's `meta.json`).
- **Pydantic v2 contracts at every boundary** — strict, validated schemas throughout.
- **Test suite: 1797 tests**, one lane. On the lightweight stack that reads 1793 passed + 2 skipped: the skips are a 3-test model-loading module and one diarization check, which need the ML libraries. The orchestrator's ML imports are lazy, so the whole suite — the orchestrator test harness included — runs on the lightweight requirements in seconds, with no model artifact and no network. A service counts as heavy if it imports an ML library *or* loads a model artifact; heavy means mocked. The D6 model bake-off harness in `app/evaluation/bakeoff/` (Sprint 7 Phase 1) has its own tests in `app/evaluation/tests/`, which run locally and, by design, stay outside CI's pytest run; CI's ruff still lints them.
- **CI:** GitHub Actions on every push to `main` and every pull request into it: a lint job on Python 3.11 (ruff; mypy as a hard gate over `app/insights`, `app/agent_brain`, `app/utils` and `app/security`; a gitleaks scan of the working tree) and a pytest job on Python 3.10 and 3.11 that installs only the lightweight requirements, so it needs no model downloads.
- **Security tier:** X-API-Key auth (production with no keys configured fails closed: every protected request returns 503), per-caller rate limiting (by API key, else client IP), payload-size caps, key and size checks that run before a request body is read, magic-byte upload sniffing (415 on fakes), ffmpeg subprocess timeout, job-artifact TTL, docs hidden in production, and HMAC-SHA256-signed callbacks with a timestamp-bound v2 signature. Replay resistance also needs the receiver to enforce the freshness window and de-duplicate on the verified v2 signature ([`DOCS/JAVA-CALLBACK-V2.md`](DOCS/JAVA-CALLBACK-V2.md)).
- **Egress is documented.** Fact-checking sends claim subjects to external providers. `POST /v1/fact-check` does so on every call, on both entry points, and no setting turns it off. Fact-check enrichment inside `/v1/process-audio` is opt-in and off by default. Every external destination is enumerated in [`DOCS/DATA-FLOW.md`](DOCS/DATA-FLOW.md). Apart from `/v1/fact-check`, the insight-only image makes no outbound calls; the full pipeline also contacts the model hosts listed in DATA-FLOW §3. Opening `/docs` or `/redoc` (served outside production) makes your browser load the docs UI from the public hosts listed in DATA-FLOW; the service itself makes no call for it, and if your browser cannot reach those hosts, the pages render blank.
- **Performance work is measured, not asserted.** Speaker alignment was ~27× faster after bounding two quadratic scans, output verified byte-identical across eight fixture shapes; the Agent Brain's duplicate sweep went 5.0 s → 0.15 s on a 16-minute call. Both are pinned by call-count assertions rather than wall-clock, because a constant-size output makes wall-clock a misleading signal.
- **Ops:** multi-stage non-root Dockerfile with healthcheck + docker-compose (lightweight insight-only image on port 8888).

## API surface (summary)

| Endpoint | Purpose |
|---|---|
| `POST /v1/process-audio` | Full pipeline only: audio in → insights + PDF out. `?fact_check=true` opts into external verification; `VOICEIQ_AGENT_BRAIN_AUTO_RUN=true` adds a `recommendations` key |
| `POST /v1/fact-check` / `GET /v1/fact-check/{conversation_id}` | Stand-alone claim verification; the GET lists the stored results for a conversation (404 if none) |
| `POST /v1/insights/generate`, `POST /v1/insights/generate-from-raw`; `GET /v1/insights/`, `GET /v1/insights/{session_id}` (+ `/summary`, `/speakers`, `/timeline`); `DELETE /v1/insights/{session_id}` | Build and store an insight bundle (analytics, scores, timeline, summaries) from pipeline output; list, read or delete stored bundles |
| `POST /internal/v1/agent-brain/recommendations/generate` | Action recommendations |
| `GET /healthz`, `GET /readyz`, `GET /version` | Ops (liveness, readiness, version) |

`app.main` (the full pipeline) serves every row; the lightweight `app.insight_main`, which the Docker image runs, serves every row except `POST /v1/process-audio`.

Every response key added since v1 is additive. Opt-in keys such as `recommendations` are absent when their flag is off; the one exception is `fact_checks_v2`, which is always present and carries `{"status": "disabled", ...}` when fact-checking was not requested.

## Quick start

Run the commands from the root of your clone. Windows commands are given for PowerShell; in cmd, use `Scripts\activate.bat` in place of `Scripts\Activate.ps1` to activate an environment, `set NAME=value` in place of `$env:NAME = "value"` (and `set NAME=` to clear it), and `copy` in place of `cp`.

- Lightweight service and tests: Python 3.10 to 3.14. Check with `python3 --version` (Windows: `py --version`); the `python3` that comes with Apple's Command Line Tools is 3.9, which is too old, so on such a Mac run `brew install python@3.12` and use `python3.12` in place of `python3`. CI tests 3.10 and 3.11; fresh clones were also checked on Linux with 3.11, 3.12 and 3.14 (3.13, macOS and a fresh Windows install not checked).
- Full pipeline: Python 3.10 to 3.12, in its own environment (below).

**Lightweight (insight service only — no ML downloads):**

On Debian/Ubuntu, `python3 -m venv` needs `sudo apt install python3-venv` first.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-insight.txt
python -m uvicorn app.insight_main:app --port 8888
```

On Windows (PowerShell), without activating the environment (if `py` is not found, use `python -m venv .venv` for the first line):

```powershell
py -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements-insight.txt
.venv\Scripts\python.exe -m uvicorn app.insight_main:app --port 8888
```

To activate it instead, run `.venv\Scripts\Activate.ps1`; if PowerShell reports that running scripts is disabled, run `Set-ExecutionPolicy -Scope Process Bypass` first (cmd: `.venv\Scripts\activate.bat`). Install only inside a virtual environment: the system Python on Ubuntu and Homebrew's Python refuse global installs (PEP 668).

The server keeps the terminal; stop it with Ctrl+C. Open http://127.0.0.1:8888/docs for the interactive API docs, or http://127.0.0.1:8888/healthz, which returns `{"status":"ok"}`. A safe first call is `GET /v1/insights/`, which lists the session ids of stored insight bundles (an empty list on a new database). To store one, send `POST /v1/insights/generate` a session shaped like the one `_sample_session()` builds in `app/insights/tests/test_insight_api.py` (in `/docs`: *Try it out*), then read it back with `GET /v1/insights/{session_id}`. `POST /v1/fact-check` contacts external sites on every call (see the *Egress* bullet above).

With no `.env` file, or an unedited copy of `.env.example`, the service runs in `development` mode: `/docs` is served and, with `VOICEIQ_API_KEYS` empty, API-key checks are off (each protected request logs a warning). Local runs from the clone read `.env` too, so editing it for Docker (below) changes them as well. Everything under `/v1` and `/internal` is protected; `/healthz`, `/readyz` and `/version` (which shows the mode) need no key. In `staging` or `production` with no key, protected routes return 503; with a key set (for example `VOICEIQ_API_KEYS=my-key` in `.env`, a test value only), a request without the `X-API-Key` header gets 401 and a wrong key 403; `production` also hides `/docs`, `/redoc` and `/openapi.json`. To try it, restart in `staging`, which keeps `/docs` (bash or zsh: `VOICEIQ_ENVIRONMENT=staging python -m uvicorn app.insight_main:app --port 8888`; PowerShell: run `$env:VOICEIQ_ENVIRONMENT = "staging"`, then your start command from above, and `Remove-Item Env:VOICEIQ_ENVIRONMENT` afterwards, because the variable stays set for the whole session), then, in a second terminal, run `curl -i http://127.0.0.1:8888/v1/insights/` (PowerShell 5.1: `curl.exe`); it returns 503 with no key set, or 401 if `VOICEIQ_API_KEYS` is set. Every setting is listed in `.env.example`; the SQLite database defaults to `./data/insights.db`, relative to the working directory.

**Tests** (after the lightweight install, with `.venv` activated; in a new terminal, activate it again first; no `PYTHONPATH` needed):

```bash
python -m pytest app/insights/tests/ app/agent_brain/tests/
```

On Windows without activating, run `.venv\Scripts\python.exe -m pytest app/insights/tests/ app/agent_brain/tests/`. Expected on the lightweight stack: the passed and skipped counts given under *Engineering highlights*; in the full-pipeline environment the skipped tests run too. Always pass both paths: a bare `pytest` at the repository root also collects the legacy `tests/` folder and stops with collection errors. On Python 3.14 the run also reports about 86,600 `DeprecationWarning`s, almost all about `asyncio.iscoroutinefunction`, raised inside pytest-asyncio 0.24.0, FastAPI 0.115.6 and the Starlette it pulls in, not in the repository's code; the result is the same. Lint, type checks, commit hooks and the bake-off harness tests (outside CI by design) are described in [DOCS/WORKFLOW.md](DOCS/WORKFLOW.md), whose development environment uses Python 3.10 to 3.12.

**Or with Docker (insight service only):**

Needs Docker with the Compose plugin, v2 or later (`docker compose version`); Docker Desktop includes it. On Linux with Docker Engine, install the Compose plugin and run as a user in the `docker` group (or with sudo). Stop any local server on port 8888 first. The first command below works in bash, zsh and PowerShell; in Windows cmd, use `copy .env.example .env`.

```bash
cp .env.example .env
docker compose up --build -d
docker compose ps
```

The first build pulls a Python base image and builds wheels, which takes a minute or more; later builds are cached. The service is ready when `docker compose ps` shows `(healthy)`, which can take up to about 30 seconds (until then it shows `(health: starting)`); then open the same URLs, and `docker compose logs -f voiceiq-app` follows the log (Ctrl+C stops following, not the container). `docker-compose.yml` reads `.env`; `docker compose up` stops with "env file ... not found" if `.env` is missing. `.env.example` sets `VOICEIQ_ENVIRONMENT=development`, which overrides the image's `production` default, so the container behaves like the lightweight run above. For anything beyond a local try-out, make a long random key for `VOICEIQ_API_KEYS`, for example the output of `python3 -c "import secrets; print(secrets.token_urlsafe(32))"` (Windows: `py` in place of `python3`), and set `VOICEIQ_ENVIRONMENT=production` and `VOICEIQ_API_KEYS` in `.env`, then run `docker compose up -d` again to re-create the container (`docker compose restart` keeps the old values). Compose publishes the container only on this machine's loopback address, 127.0.0.1:8888, names it `voiceiq-app`, and restarts it whenever Docker starts until you stop it. The service itself serves plain HTTP: to reach it from other machines, put a reverse proxy that terminates TLS in front of it instead of widening the port binding (see [DOCS/SECURITY.md](DOCS/SECURITY.md#how-the-service-is-deployed)). `docker compose down` stops and removes the container and keeps the data volume; `docker compose down -v --rmi all` also deletes the data volume (the SQLite database: stored insights and fact-check results) and the built image.

Docker keeps its build cache, which holds the `python:3.11-slim` base layers and this project's build steps, even after `docker compose down -v --rmi all`; if you no longer need it, `docker builder prune -a` clears all of Docker's unused build cache (for every project, not only this one). If `docker image ls python:3.11-slim` lists the base image itself and nothing else on your machine uses it, `docker image rm python:3.11-slim` removes it. There is no container for the full pipeline. More on the image and compose file: [DOCS/SYSTEM.md §2](DOCS/SYSTEM.md#2-docker-image-and-compose).

**Full pipeline (ASR + diarization + NLP; outside Docker):**

Prerequisites (on macOS the full pipeline needs Apple Silicon: torch 2.8.0 has no wheels for Intel Macs):

- Python 3.10 to 3.12, in its own virtual environment (`requirements.txt` pins `torch==2.8.0`): `python3.12 -m venv .venv-full`, then `source .venv-full/bin/activate` (any 3.10 to 3.12 interpreter works; macOS: `brew install python@3.12` first); Windows: `py -3.12 -m venv .venv-full` (without `py`, use `python -m venv .venv-full` with a 3.10 to 3.12 `python`), then `.venv-full\Scripts\Activate.ps1` (if scripts are disabled, see the `Set-ExecutionPolicy` note above). Run every command below in that activated environment.
- ffmpeg (with ffprobe) on PATH: macOS `brew install ffmpeg`; Debian/Ubuntu `sudo apt install ffmpeg`; Windows `winget install Gyan.FFmpeg`, then open a new terminal at the root of your clone and activate `.venv-full` there. Once the server runs, http://127.0.0.1:8000/readyz reports whether ffmpeg was found (503 if not).
- A Hugging Face read token from an account that has accepted the user conditions of `pyannote/speaker-diarization-3.1` and `pyannote/segmentation-3.0`. Without the token, or without that access, diarization falls back to a one-speaker mock and the response's warnings carry `DIARIZATION_UNAVAILABLE` and `MOCK_DIARIZATION_USED`.

pip installs PyPI's default torch build for your platform (on x86-64 Linux the CUDA build, itself a download of several GB). The first request downloads Whisper `base`, the pyannote models and the NLP models listed under *What it does* (several GB; see [DOCS/DATA-FLOW.md](DOCS/DATA-FLOW.md) §3), so it can take many minutes; progress shows in the server's terminal. CI installs only `requirements-insight.txt`, so this stack is not tested in CI. In the block below, `python --version` should print 3.10, 3.11 or 3.12, and `en_core_web_sm` is the spaCy keyword model, which no requirements file declares. In PowerShell, set the token with `$env:PYANNOTE_AUTH_TOKEN = "hf_..."` in place of the `export` line, or put `PYANNOTE_AUTH_TOKEN` in `.env`.

```bash
python --version
python -m pip install -r requirements.txt
python -m spacy download en_core_web_sm
export PYANNOTE_AUTH_TOKEN=hf_...
python -m uvicorn app.main:app --port 8000
```

Then, in a second terminal at the root of your clone (no environment needed; in Windows PowerShell 5.1 type `curl.exe`, because `curl` there is an alias for `Invoke-WebRequest`):

```bash
curl -X POST http://127.0.0.1:8000/v1/process-audio -H "X-API-Key: <key>" -F "file=@/path/to/your/call.wav" --create-dirs -o data/response.json -w "HTTP %{http_code}\n"
```

Use a .wav, .mp3, .m4a or .flac file of your own. curl prints the HTTP status last: 200 on success; another extension gets 400 and content that is not audio gets 415, with the reason in `data/response.json`. `<key>` is one of the comma-separated keys in `VOICEIQ_API_KEYS`; in development with no keys set, any value or no header is accepted. The response carries the transcript and the PDF report (as base64), hence `-o`; it goes into `data/`, which git ignores. Each request also keeps your uploaded audio, its transcript, the PDF (`artifacts/report/report.pdf`) and the insights under `data/jobs/<job id>/` (the response's `pipeline_meta.job_dir`); by default the service deletes them after 24 hours, but only while it runs, so delete them yourself when you are done.

**Clean up:** if you used Docker, run `docker compose down -v --rmi all` first, while `.env` still exists; it also deletes the data volume and the built image, which plain `docker compose down` keeps. Then stop any local server with Ctrl+C and delete `.venv`, `.venv-full`, `data/` (the SQLite database and any job folders) and `.env` if you created one. After a full-pipeline run, the downloaded models (several GB) stay in `~/.cache/whisper`, `~/.cache/huggingface` and `~/.cache/torch/pyannote` (on Windows, in the `.cache` folder of your user profile; details in [DOCS/SYSTEM.md §4](DOCS/SYSTEM.md#model-caches-full-pipeline-only)); delete them if nothing else on your machine uses them.

## Repository structure

```
app/
├── main.py / insight_main.py   # full vs lightweight entrypoints
├── pipeline/                   # orchestrator — run() decomposed into named _run_<stage> methods over a _PipelineState; 5 hard-fail gates, per-stage timings
├── services/                   # ASR, diarization, alignment, sentiment, topics, ...
├── insights/                   # 9 insight engines + models + API + SQLite repository
├── agent_brain/                # 5 rule-based agents + language-keyed extraction + HMAC callback client
├── routes/ · utils/
DOCS/                           # handoff docs, data-flow/egress record, and the planning
                                # + decision registers for in-flight work
.github/workflows/test.yml      # CI (lint job + light test matrix)
Dockerfile · docker-compose.yml
```

## Honest limitations

- Emotion, intent and gender are **heuristics**, not trained models — labelled as such in the output.
- No published accuracy metrics; the evaluator ships proxy metrics (latency, coverage, distributions). WER/DER evaluation requires supplying ground-truth data.
- **Fact-checking covers six narrow claim types** (currency rate, commodity price, crypto price, stock price, weather, static fact). A general business call typically contains none of them, so the current engine correctly finds nothing on most real audio. Broadening this to open-ended claims is planned work, not shipped.
- **Extraction vocabulary is English-only today.** The routing that selects a per-language vocabulary is in place and tested; the Urdu and Arabic tables are deliberately empty, because guessing terms in a language you don't speak produces confident, untraceable false positives. Non-English input falls back to English behaviour.
- Diarization degrades with heavy overlap or noise; warnings make this visible instead of hiding it.
- Results are decision support, not ground truth.

## Project status

- **Works today on `main`:** the audio pipeline (transcript, speakers, NLP enrichment, PDF report), the Insight Service's nine engines, live v1 fact-checking (claims checked against external sources), the Agent Brain and the security tier described above.
- **In progress:** Sprint 7, a fact-check agent on an open-source language model, planned in eight phases (0 to 7).
- **Phase 0 (contract and scope lock):** complete, signed on 2026-10-19.
- **Phase 1 (model bake-off):** in progress. The gold set is frozen (v1.0), and the bake-off harness (milestones H1 to H5b) is built and has been used for one real run; an optional Markdown report renderer (H5c) and two memory-measurement tools are still to come (the JSON report is the report of record). The first bake-off run, on the night of 2026-12-02, pinned no model; a [signed decision of 2026-12-07](DOCS/DECISIONS.md#58-d6-revisited-a-second-bake-off-run-under-a-new-criteria-note-s4) calls for a second run, on redeveloped prompts and a fresh sealed held-out set, under a new criteria note (S4) that is still to be signed.
- **Phases 2 to 7:** not started. No fact-check agent application code exists yet; the bake-off harness and the demo are evaluation tooling under `app/evaluation/`.
- **Demo:** a fact-check demo on synthetic transcripts, on a model that is not pinned, was accepted by the project owner on 2026-11-28.
- **More:** live status, progress and the next milestone: [`DOCS/FACT-CHECK-AGENT-STATUS.md`](DOCS/FACT-CHECK-AGENT-STATUS.md). The docs index, with a reading order: [`DOCS/00-index.md`](DOCS/00-index.md).

## Planned work

In-flight design lives in `DOCS/`, with decisions recorded as they are signed rather than assumed:

| Doc | What it covers |
|---|---|
| [`FACT-CHECK-AGENT-STATUS.md`](DOCS/FACT-CHECK-AGENT-STATUS.md) | Live status of the fact-check agent: current phase, progress, blockers, next milestone |
| [`FACTCHECK-AGENT-PHASE-0.md`](DOCS/FACTCHECK-AGENT-PHASE-0.md) | Open-source-LLM fact-check agent: frozen contracts, compatibility policy, privacy boundary, and the signed decision register |
| [`N4B-MULTILINGUAL-STRATEGY.md`](DOCS/N4B-MULTILINGUAL-STRATEGY.md) | Urdu/Arabic support — measured as a vocabulary gap rather than a model gap |
| [`JAVA-CALLBACK-V2.md`](DOCS/JAVA-CALLBACK-V2.md) | Replay-resistant callback signature; the Java side is outstanding |
| [`DATA-FLOW.md`](DOCS/DATA-FLOW.md) | Every point where data leaves the host |

## License

MIT — see [LICENSE](LICENSE).
