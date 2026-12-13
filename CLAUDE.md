# VoiceIQ Insight Service — Project Context

This file is the project brief for any AI assistant working on this repo. Read it first before answering, suggesting changes, or running tools.

## What this project is

**VoiceIQ Insight Service** is a production-grade, FastAPI-based conversation analytics pipeline. It ingests audio, processes it through an ASR + diarization + NLP stack, and emits structured intelligence (insights, scores, timelines, summaries) plus a PDF report.

**Repo:** https://github.com/HAMZAJAWED12/Voice-iq

**High-level flow:**

```
Audio Upload → ASR → Diarization → Alignment → Metadata → NLP Enrichment
            → Insight Service → PDF Report → API Response
```

The Insight Service (`app/insights/`) is the current focus of active development.

## Sprint status

**Currently open:** Sprint 7 Fact-Check Agent. Phase 0 is complete (signed
2026-10-19) and Phase 1 is in progress: the gold set is frozen as v1.0
(`6f6e3ad`, on `main` since pull request #20); on 2026-12-01 the project
owner confirmed that it meets the first Phase 1 item in the status doc's
Acceptance evidence, so one of Phase 1's six plan bullets is done; the
bake-off harness has milestones H1 to H4b on `main`, and
H5a too, now complete: its code since pull request #14, and its frozen
inputs, their hash file and a synthetic dev set since pull request #16.
H5b is complete: the project owner ruled AMB-29 on 2026-12-01 (the
run's context is 17,408 tokens for all three candidates), and the cap
sessions and expected freeze hashes are frozen on gold v1.0 (`e8b76ca`,
on `main` since pull request #22). The first real bake-off run ran on
the night of 2026-12-02; its report (2026-12-06) pins nothing under
rule 5, and on 2026-12-06 the senior sponsor chose to revisit D6 by a
new signed decision, with no runtime pin
([DECISIONS #57](DOCS/DECISIONS.md#57-first-d6-bake-off-run-nothing-pinned-d6-to-be-revisited)).
On 2026-12-07 the senior sponsor took that decision
([DECISIONS #58](DOCS/DECISIONS.md#58-d6-revisited-a-second-bake-off-run-under-a-new-criteria-note-s4),
on `main` since pull request #25):
nothing pinned now, and a second bake-off run with Qwen3-4B and
Qwen3.5-4B only (Qwen3-8B dropped), on prompts redeveloped on non-gold
synthetic material only and gated on a fresh sealed held-out set in
place of gold v1.0; Phase 2 may proceed with Phase 1 shown as not
complete. Still to come are those prompts, that held-out set and
criteria note S4, which fixes them and is signed before any held-out
row reaches a model; any later run first stops the WSL VM swapping.
The fact-check demo, the plan's fallback for 2026-11-30, is also on `main` and
was accepted by the project owner on 2026-11-28.
A few values are still open (PHASE-0 §8). Live status, progress
and the next milestone: [`DOCS/FACT-CHECK-AGENT-STATUS.md`](DOCS/FACT-CHECK-AGENT-STATUS.md).
Decision status lives **only** in the register,
[`DOCS/FACTCHECK-AGENT-PHASE-0.md` §1](DOCS/FACTCHECK-AGENT-PHASE-0.md#1-decision-register) —
link to it, never copy it. Also open: **N4b multilingual
(ur/ar)** — Phase 1 (wiring) and **L5
(production caller) are both shipped**; Phase 2 (vocabulary) is blocked on
decision **L1** alone. See `DOCS/N4B-MULTILINGUAL-STRATEGY.md`. N4b-2 waits
on Sprint 7 Phase 2. **Tier 3 Wave E is now closed** — E1/E1.b/E2/E3/E4/E5
all done.

> **N4b, in one line:** the extraction layer's ur/ar failure is a *vocabulary*
> gap, not a model gap. Whisper's detected language was already captured by
> `ASRService` (`asr_meta.language`) and thrown away — so no language-detection dep is
> needed either. Only native-script *person names* need a model, and that
> reuses the Sprint 7 model server rather than adding spaCy/Stanza.
>
> **Phase 1 state (do not redo):** `extraction/language.py` holds
> `resolve_language()` + `vocabulary_for()`; every extractor and agent takes a
> `language` argument and selects a language-keyed table; `AgentContext.language`
> is **read**, not write-only. Each table has exactly one populated key, `"en"`,
> holding the pre-N4b terms verbatim. **`vocabulary_for()` treats an absent key
> and an empty key identically, both falling back to English** — so adding a
> language is *data*: add the key, it takes effect. Don't restructure the
> tables; fill them.
>
> ⚠️ **The one trap: do not invent ur/ar terms.** L1 is native-speaker work;
> guessed vocabulary in a language you don't speak yields confident,
> untraceable false positives in a customer-facing recommendation.
>
> **L5 closed** — `_run_agent_brain` (orchestrator, between insights and PDF)
> is `to_context`'s production caller. Opt-in:
> `VOICEIQ_AGENT_BRAIN_AUTO_RUN=true` adds a `recommendations` key; off, the
> key is omitted entirely. That also wired the Java HMAC callback and the
> `min_confidence` filter, which had been documented since Sprint 6 and never
> read. **`FactCheckReviewAgent` is dormant on this path until Sprint 7
> Phase 6** — it needs a `FactCheckResponse`, which D2 makes unavailable
> there. The other four agents are live. Under **D10** (register: PHASE-0 §1)
> the dormancy is time-bounded: the fact-check job re-runs every downstream
> consumer. Nothing in today's code changes — D10 is a Phase 6 obligation.

> **Sprint 7 hard constraints** (from Phase 0; decision status lives only in
> the register, [`DOCS/FACTCHECK-AGENT-PHASE-0.md` §1](DOCS/FACTCHECK-AGENT-PHASE-0.md#1-decision-register)
> — link, never copy. Do not reopen them without the owner):
>
> 1. **New tables only** (D1). The repo has no Alembic; `init_db()` is
>    `create_all()`, which creates missing *tables* and never `ALTER`s one.
>    A column added to an existing table lands on a fresh DB and is silently
>    absent on one with prior data — every fresh-DB test passes.
> 2. **Job-based execution** (D2). `/v1/process-audio` returns before the
>    agent finishes, so `fact_check_report` is a *state envelope*
>    (`pending|complete|failed|disabled|skipped`) and
>    `GET /v2/fact-check/{runId}` is required, not optional. The PDF must
>    not ship with a silently empty fact-check section.
> 3. **v1 is frozen.** `FactCheckRequest`/`Response`, `ClaimType`, `Verdict`,
>    `ClaimSpan`, `ConfidenceLabel` and every type, field constraint and
>    `GET /v1` row key reachable from the v1 request, response and GET row
>    may not be added to, removed, renamed or retyped (PHASE-0 §2.1, W2, A2
>    amendments (a) and (e)). The agent gets its own models.
> 4. **No default in the verdict map.** Done for v1 in `1cd5350`:
>    `pipeline_adapter._VERDICT_TO_STATUS` is typed
>    `dict[Verdict, FactCheckStatus]`, indexed directly, and pinned by
>    `test_verdict_map_is_total` (coverage of the `Verdict` literal via
>    `get_args`) — an unmapped verdict raises. The v2 verdicts need their own
>    exhaustive map with the same literal-coverage test; never re-add a
>    `.get(..., "UNVERIFIED")` default, under which `CONTRADICTED` would
>    silently drop from `CRITICAL` to `HIGH`. Non-checkable statements are
>    excluded *before* mapping — otherwise every opinion in a call generates a
>    manual-review recommendation.
> 5. **The job re-runs every downstream consumer** (D10) — Agent Brain first,
>    then the PDF. Adding a third consumer means adding a row to the list in
>    §D10, not rediscovering the rule.
>    ⚠️ **Phase 6 trap:** that makes the Agent Brain run **twice** per
>    session, so the Java callback must fire **exactly once** — only on the
>    final pass. Java's replay de-duplication (on the v2 signature) does
>    *not* cover this: each send is signed separately and the two payloads
>    genuinely differ, so Java
>    would treat them as two legitimate recommendation sets for one
>    `sessionId` with no rule for which wins. Test for *exactly* one
>    dispatch, not "at least one". Exceptions and delivery rule: D10-T
>    (at most once, record then send); the accepted zero-callback cases are
>    listed in PHASE-0 §D10, and the tests use exactly that list.

> **Owner working rules** (2026-10-16):
>
> - **Claim detector:** no new heuristics until Phase 3 — only crash,
>   security or performance fixes. The known limits are listed in
>   `DOCS/FEATURES.md` §4.3 (DECISIONS #26).
> - **Size rule:** if a milestone or a security fix grows past roughly
>   twice its planned size, or needs a second rework round after review,
>   stop and ask the owner before continuing (DECISIONS #27).
> - The repository URL in this file stays.
> - **API keys are one trust group** (2026-10-17): owner policy is that only
>   the Java backend calls the service and that it stays off the public
>   internet; a deployment must meet that. No per-session ownership. Revisit
>   before any direct customer access (DECISIONS #33).
> - **One owner holds every role** (2026-10-19): the project owner (sole
>   maintainer) holds every role the Phase 0 register names (tech lead,
>   engineering manager, product, senior sponsor, infrastructure, legal) and
>   signs in each. Repo text names roles, never people. Parties outside the
>   project, such as the Java action layer team and API consumers, are not
>   covered by that signature (DECISIONS #50).

## Project knowledge set (DOCS/)

Human-facing reference docs, each verified against code and git (first line
names the commit): [CONTEXT](DOCS/CONTEXT.md) (background, stakeholders,
timeline, blockers) · [EXPLANATION](DOCS/EXPLANATION.md) (plain English) ·
[ARCHITECTURE](DOCS/ARCHITECTURE.md) (current code structure) ·
[SYSTEM](DOCS/SYSTEM.md) (runtime, settings, CI) ·
[FEATURES](DOCS/FEATURES.md) · [SECURITY](DOCS/SECURITY.md) ·
[DECISIONS](DOCS/DECISIONS.md) · [WORKFLOW](DOCS/WORKFLOW.md) ·
[CHANGES](DOCS/CHANGES.md). This file stays the AI brief; those docs are the
human view. The repo is public: keep them public-safe (roles, not names; no
internal URLs, credentials or exploit-level security detail — the detailed
security gap list is tracked privately).

**Rule — what every milestone must update** (full table: [WORKFLOW.md](DOCS/WORKFLOW.md#what-to-update-after-each-milestone)):

- Always: [FACT-CHECK-AGENT-STATUS.md](DOCS/FACT-CHECK-AGENT-STATUS.md)
  (milestone to *Completed* with commit and test evidence, next one promoted,
  date row) and [CHANGES.md](DOCS/CHANGES.md) (new commits, counts from git).
- When the test count changes: the *One test lane* table below and
  `README.md` line 34 (re-measured, never derived for the light lane).
- When the change touches them: [DECISIONS.md](DOCS/DECISIONS.md) (a decision
  signed or implemented), [FEATURES.md](DOCS/FEATURES.md) (user-visible
  behaviour), [SECURITY.md](DOCS/SECURITY.md) (a control or limitation, in
  general terms), [ARCHITECTURE.md](DOCS/ARCHITECTURE.md) (structure, routes,
  fault boundaries), [SYSTEM.md](DOCS/SYSTEM.md) (settings, runtime, CI),
  [DATA-FLOW.md](DOCS/DATA-FLOW.md) (anything leaving the host),
  [EXPLANATION.md](DOCS/EXPLANATION.md), [CONTEXT.md](DOCS/CONTEXT.md),
  [WORKFLOW.md](DOCS/WORKFLOW.md) and [00-index.md](DOCS/00-index.md).
- Refresh the `Last verified: <date>, <commit>` line of every doc you change.

## Engineering standards (STRICT)

These are non-negotiable. Violations have cost time before — uphold them.

1. **Clean architecture.** Every feature is its own engine + models + tests. Never mix logic across engines. Layout: `core/<feature>_engine.py`, `models/<feature>_models.py`, `tests/test_<feature>.py`.
2. **Production safety.** Handle empty sessions, missing sentiment/emotion, null values. Use safe defaults. No crashes from upstream gaps.
3. **Pydantic everywhere.** Strict, validated types. Don't break the existing schema without explicit reason.
4. **Explainability.** Every output must include `reason` and `evidence`. No black-box decisions.
5. **Score discipline.** All scores `0.0 ≤ score ≤ 1.0`. Use the `_clamp()` helper everywhere.
6. **Timeline integrity.** Apply thresholds carefully. Don't introduce noisy markers. Avoid over-triggering.
7. **Code quality.** No redundant calculations, no duplicated logic, no unused imports. Keep functions focused.

## Orchestration + fault isolation

Fault handling lives at the **service boundary, not inside the engines.**

- `InsightRuleEngine.run` composes five sub-engines (signal aggregation → timeline → escalation → inconsistency → scoring). It deliberately has **no internal `try/except`**: a sub-engine exception propagates up by design. Do not add per-sub-engine fallbacks there — it would mask real failures and produce silently-partial bundles.
- The single fault boundary is `InsightService` (`app/insights/service.py`): the `analytics → rule → summary` call chain runs inside one `try/except` that converts any engine failure into a `status="error"` response with the validation result preserved. Keep new orchestration failure handling at this layer.
- Engines still uphold standard #2 (production safety) for *upstream data gaps* — empty sessions, missing sentiment, nulls — via safe defaults. That is different from *engine-level faults*, which are the service's responsibility.

**Two fault-isolation models live in this repo — pick by topology, not preference:**

| | `InsightRuleEngine` (insight pipeline) | `AgentRunner` (agent brain) |
|---|---|---|
| Topology | **Linear** dependency chain (each stage feeds the next) | **Independent fan-out** (agents don't depend on each other) |
| On a component fault | **Raise** — propagate up | **Catch + log + skip** that one agent |
| Partial output | Invalid — a missing mid-stage corrupts everything downstream | **Valid** — the other agents' recommendations still stand |
| Fault boundary | `InsightService` try/except → `status="error"` | inside `AgentRunner` itself (per-agent try/except) |

The reason they differ: in a linear pipeline a swallowed mid-stage failure produces a *silently wrong* bundle, so failing loud is safer. In an independent fan-out, one agent crashing should not deny the user the other four agents' correct output, so isolating per-agent and returning partial results is safer. Do not "harmonise" these — applying the rule-engine rule to the runner would drop good recommendations; applying the runner rule to the pipeline would hide corruption.

## Security + authenticity rules

- Don't expose internal logic in API unnecessarily.
- Don't log sensitive transcript content.
- Don't modify upstream ASR/NLP outputs.
- Don't fabricate signals — only derive from real data.
- All outputs must be traceable and justifiable.

## Testing requirements

For every new feature:

- Unit tests for core logic.
- Edge cases: empty input, neutral conversation, extreme values.
- Integration safety — must not break the pipeline.
- Tests live under `app/insights/tests/` and `app/agent_brain/tests/`.

Run locally:

```bash
.venv\Scripts\python.exe -m pytest -v app/insights/tests/ app/agent_brain/tests/
```

CI runs the same command on every push to `main` via `.github/workflows/test.yml`, against the lightweight `requirements-insight.txt` stack only — not the heavy ML deps. A bare `pytest` at the repo root also collects the broken legacy `tests/` folder and aborts during collection — always pass the two paths.

### One test lane (since N2) — the counts reconcile

| Where | Command | Count |
|---|---|---|
| Local (heavy deps installed) | `pytest app/insights/tests/ app/agent_brain/tests/` | **1797** |
| CI `test` job (light, 3.10 + 3.11) | same command, no `--ignore` | **1793 + 2 skips** |

1793 + the 3-test `test_model_load_concurrency.py` module (module-level `pytest.importorskip` of torch, transformers, soundfile, huggingface_hub and pyannote.audio, reported as a single skip) + `test_the_allowlisted_names_are_the_real_classes` in `test_diarization_service.py` (a function-level `pytest.importorskip`, the second skip) = 1797. Nothing is lost in CI.

Both figures were measured on 2026-10-24 at `670b4de`. The local `.venv` now also holds heavy packages (torch 2.8.0, pyannote.audio 3.3.2), so the full command there gives the heavy figure, 1797 passed. The light figure, 1793 passed and 2 skipped, comes from the same `.venv` with the heavy packages blocked from import; that run gave 1790 passed and 2 skipped at `9887e0b`, the previous measurement. CI confirms the light figure on the next pull request. Reproduce the CI figure locally on a light-only venv (1793 passed, 1 skipped):

```bash
.venv\Scripts\python.exe -m pytest app/insights/tests/ app/agent_brain/tests/ --ignore=app/insights/tests/test_model_load_concurrency.py -q
```

CI job logs are **not** readable without repo-admin rights (`GET /actions/jobs/{id}/logs` → `403 Must have admin rights to Repository.`), and the workflow emits its `::error::` annotation only on failure — so on a green run there is no way to read the count back out of CI. That local command is the check.

Keep these numbers current — a stale reconciliation is worse than none, because the next person cannot tell a real gap from drift.

`orchestrator.py` imports its eight ML-backed services **inside** the `_run_<stage>` methods, so importing it pulls nothing heavy and `test_orchestrator.py` runs on `requirements-insight.txt`. The separate ~8–12 minute `orchestrator-harness` job is retired. Verified in a venv built from the light requirements alone: harness 51/51 in ~8 s, full suite ~16 s.

**Keep new heavy imports out of `orchestrator.py`'s module scope** — put them in the stage method that uses them, or the light lane breaks again. Four services that only *look* heavy are deliberately module-scope: `FactCheckService` (the legacy regex candidate scan — no httpx, no I/O), `PDFService` (fpdf), `normalize_to_wav` (subprocess), and `EmotionService`, which guards its torch import in its own try/except.

**Harness services must be mocked, not run real, when they touch model artifacts.** `KeywordService` looks pure-python but calls `spacy.load("en_core_web_sm")` and builds a `SentenceTransformer`. The spaCy model is a separate `python -m spacy download` artifact declared in no requirements file — present on a dev machine, absent in CI. That divergence passed locally and failed CI with `KEYWORDS_FAILED`. Rule: a service is **heavy** if it imports an ML lib **or** loads a model artifact; heavy ⇒ mocked. Never fix this class of failure by installing the model in CI — a safety net must not depend on model artifacts or a network fetch.

## CI pipeline notes

`.github/workflows/test.yml` deliberately installs only `requirements-insight.txt` (FastAPI, Pydantic, SQLAlchemy, pytest, httpx) — not `requirements.txt`. The heavy ML deps (torch, whisper, pyannote, transformers) would push CI runtime from ~30 seconds to 8–12 minutes and burn free Actions minutes. Insight tests don't need them. If you ever add tests that genuinely require the heavy stack, create a *separate* workflow file or job — don't bolt it onto this one. (There is no such job today: N2 made the orchestrator's ML imports lazy, so the harness rejoined this lane and the old `orchestrator-harness` job was retired.)

**Diagnosing a CI failure without log access.** GitHub now requires sign-in to read Actions logs even on public repos, and `GET /actions/jobs/{id}/logs` returns `403 Must have admin rights`. Annotations, however, *are* readable unauthenticated. The `test` job therefore pipes pytest output to a file and, on failure, emits the tail as a `::error::` annotation. Read it with:

```bash
curl -s https://api.github.com/repos/HAMZAJAWED12/Voice-iq/actions/runs/<RUN_ID>/jobs
curl -s https://api.github.com/repos/HAMZAJAWED12/Voice-iq/check-runs/<JOB_ID>/annotations
```

Keep that step — it is the only way to see why the harness failed without repo-admin rights.

## Working with this repo

- **OS:** Windows. PowerShell is the default shell. Paths use backslashes.
- **OneDrive:** The repo lives inside a synced OneDrive folder. This causes occasional `index.lock` collisions during git operations — pause OneDrive sync if git starts fighting itself.
- **Python:** Use the project `.venv` for local work. CI tests on a Python 3.10 + 3.11 matrix.
- **Interpreter trap:** a bare `python`/`pytest` on PATH may resolve to a different interpreter (e.g. `D:\Downloads\python`) that is **missing the project deps** (`pydantic_settings`, etc.) — collection then dies with confusing `ModuleNotFoundError`s. Always run via the venv: `.venv\Scripts\python.exe -m pytest ...` / `.venv\Scripts\python.exe -m mypy ...`. `where python` surfaces the trap.
- **Git editor:** Set to `notepad` to avoid vim swap-file disasters: `git config --global core.editor notepad`.
- **Never** run `git add .` without checking `git status` first — it has previously staged the entire `.venv` (10,000+ files).
- **Security config knobs (Tier S).** All `VOICEIQ_`-prefixed env vars: `JOB_RETENTION_HOURS` (default 24, `0` disables the job-artifact purge), `RATE_LIMIT_ENABLED` / `RATE_LIMIT_PROCESS_AUDIO` (`30/minute`) / `RATE_LIMIT_FACTCHECK` (`60/minute`), `FACTCHECK_AUTO_ENRICH` (default **false** — `/v1/process-audio` no longer fact-checks unless asked; pass `?fact_check=true` per request). Setting `ENVIRONMENT=production` additionally hides `/docs`, `/redoc`, `/openapi.json` and makes missing `VOICEIQ_API_KEYS` fail closed with 503 (`staging` fails closed too).
- **Owner-decided limits (2026-10-17, DECISIONS #35–#39).** `PROCESS_AUDIO_MAX_RUNNING` 1 / `PROCESS_AUDIO_MAX_WAITING` 2 / `PROCESS_AUDIO_RETRY_AFTER_SEC` 30 (503 beyond), `MAX_AUDIO_SECONDS` 7200 (413 `AUDIO_TOO_LONG`, a fifth hard-fail gate), `RATE_LIMIT_INSIGHT_WRITE` `60/minute` / `RATE_LIMIT_INSIGHT_READ` `120/minute`, `FACTCHECK_MAX_CLAIMS` 25 / `FACTCHECK_RUN_DEADLINE_SEC` 20, `DB_RETENTION_DAYS` 30 (the retention sweep runs from each app's lifespan, at startup and hourly). `/readyz` is the readiness probe; `/healthz` stays liveness.

## Next-task candidates (pick one when ready)

### ✅ Tier 3 Wave E — CLOSED (structural hardening)

Nothing here is a candidate any more; kept as the record of what each item
turned out to be. Wave E was deferred from the original Tier 3 pass.

- ✅ **Consolidate `_clamp()` (E1 / E1.b).** Done — single `core/_math.py:clamp`; `scoring_engine`, `signal_aggregation`, `inconsistency_engine`, and `factcheck/scorer` all repointed.
- ✅ **MIME / magic-byte upload check (E4).** Done — `app/utils/audio_sniff.py` rejects non-audio uploads with 415; extension check kept as first gate.
- ✅ **E2 — orchestrator decomposition COMPLETE (Phase 1 + Phase 2).**
  - *Phase 1* built the behavioral safety net `app/insights/tests/test_orchestrator.py`: **51 tests, `orchestrator.py` 100% covered**, real `JobIO(base_dir=tmp_path)`, 12 side-effect points mocked `autospec=True` (7 heavy ML services + 2 audio utils + FactCheckService + byte-producing PDFService + KeywordService), 5 cheap services real. Two crown-jewel invariants pin the fault contract: `test_exactly_four_hard_fail_gates` (only `MISSING_INPUT_AUDIO` / `AUDIO_NORMALIZATION_TIMEOUT` / `AUDIO_NORMALIZATION_FAILED` / `AUDIO_SILENT_OR_NEAR_SILENT` hard-fail; since 2026-10-17 also `AUDIO_TOO_LONG`, and the test is `test_exactly_five_hard_fail_gates`) and `test_late_stage_exception_never_flips_status` (every other stage is fail-soft). Stage order locked via the insertion-ordered `timings_ms` keys.
  - *Phase 2* decomposed `run()` (~530 LOC) into a **75-line stage sequence** of `_run_<stage>` methods. Shared state is one mutable `_PipelineState` dataclass (23 fields); the early-return gates (four then, five now) raise a private `_HardFail` that `run()` catches once. The harness ran green 51/51 after every single extraction — refactor changed shape, not behavior. `orchestrator.py` is 100% covered; **the harness is now a regression net for future edits.**
  - Extending this pattern to new stages: add a `_run_<stage>` method + a `_PipelineState` field, call it from `run()`, and add a stage-class in the harness. Making the top-level ML imports lazy (so the harness rejoins the light CI job) was done in N2 (`9e57cb4`, `4df98c6`).

- ✅ **E3 — O(n²) hot paths in `alignment_service`. DONE**, in two passes.
  - *N3a* (`5c43f45`) built the characterization net first — `app/insights/tests/test_alignment_service.py`, **90 tests**. The file had zero tests of its own before that; its 78% coverage was incidental, from `test_orchestrator.py` driving it through the pipeline.
  - *N3b* (`1f79131`) bisect-bounded both scans. `_align_words_to_diarization` went 0.72 s → 0.040 s.
  - *Completion pass* fixed the half that was still quadratic. **N3b bounded `hi` but not `lo`** — `candidates = asr[:hi]` restarted at index 0 on every window, so window *i* rescanned segments 0..*i*: 600·601/2 = 180,300 `_overlap` calls, a constant-factor halving of 360k rather than the O(log A + k) the docstring claimed. The fix adds a lower bound.

  **The trap, if you ever touch this again:** the lower bound cannot bisect raw segment *ends*, because ends are **not sorted** — one long early segment finishes after several later ones. Bisecting raw starts or raw ends silently skips that long segment and picks the wrong winner. The bound must use a **running maximum of ends** (`max_ends`), which is non-decreasing by construction and therefore bisectable. `test_alignment_service.py` covers this shape; the differential fixture named `long_early_segment` exists specifically to catch it.

  **Final numbers** on the 60-minute fixture (600 ASR segments / 6000 words / 600 diarization turns):

  | | original | after N3b | after completion |
  |---|---|---|---|
  | `align()` wall-clock, mean | ~1150 ms | ~441 ms | **~42 ms** |
  | `_best_asr_for_window` cumulative | ~1.19 s | 0.778 s | **0.005 s** |
  | `_align_words_to_diarization` cumulative | ~0.72 s | 0.040 s | **0.034 s** |
  | total function calls | — | 774,085 | **57,085** |

  ~27× end-to-end vs the original. Output verified **byte-identical** (sha256 over canonical JSON, 8 fixture shapes) — use sha256, never `hash()`, which is `PYTHONHASHSEED`-randomized and will report a false difference between runs.

### Other candidates

- Docker: a full-pipeline image for `app.main` (the light image, compose and the README local-run steps already exist).
- CHANGELOG: start a `CHANGELOG.md` with the Sprint 1–4 history backfilled.
- New engine: e.g., a Trust Engine, a Persona Engine, or a Conversation Quality Engine — would follow the same pattern as `escalation_engine.py` and `inconsistency_engine.py`.

## Style for AI assistants

- Be terse. The user reads diffs — don't summarize what just changed.
- Prefer plans before edits when the task is non-trivial. Use plan mode (`Shift+Tab`) for risky refactors.
- Use the `/security-review` slash command before any push that touches auth, secrets, or external API calls.
- Always read this file at the start of a new session.
