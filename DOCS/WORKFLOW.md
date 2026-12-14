Last verified: 2026-12-14, 1e036fd
# Workflow

How work gets done in this repository: branches, the local Python environment, the checks, the commit rules and the milestone loop. AI assistants read [CLAUDE.md](../CLAUDE.md) first. For where Sprint 7 stands, see [FACT-CHECK-AGENT-STATUS.md](FACT-CHECK-AGENT-STATUS.md). For what the project is, see [CONTEXT.md](CONTEXT.md).

## Before every commit

Run these from the repository root. At `670b4de` (2026-10-24) the tests (1797 passed locally; 1793 passed, 2 skipped on the light stack) and both ruff commands passed, and the mypy command below passed with `--no-site-packages` added (commit message of `670b4de`). As written, it reports one error locally (`app/utils/audio_quality.py:97`, from numpy's stubs), because the `.venv` now also holds numpy; CI's light stack has no numpy. *Lint and types* below says where each check ran.

```powershell
.venv\Scripts\python.exe -m pytest -v app/insights/tests/ app/agent_brain/tests/
.venv\Scripts\python.exe -m ruff check .
.venv\Scripts\python.exe -m ruff format --check .
.venv\Scripts\python.exe -m mypy --ignore-missing-imports --check-untyped-defs app/insights/ app/agent_brain/ app/utils/ app/security/
git status --short
```

Before a commit that touches `app/evaluation/`, also run the harness checks in [The bake-off harness tests](#the-bake-off-harness-tests). Then stage files by explicit path and commit. The pre-commit hooks run on their own.

## Branches

| Rule | Detail |
|---|---|
| Base branch | `main`. |
| Working branch | A `sprint7/<topic>` branch, normally cut from `main`. The current one is `sprint7/submission-record`, cut from `main` at `1e036fd` with `--no-track` on 2026-12-14, in its own worktree, for the docs commit that records pull requests #26 and #27, adds the README's *Project status* section, makes DOCS/00-index.md a start page and adds a short summary at the top of the status doc. `main` is at `1e036fd`: pull request #27 merged `sprint7/submission-docs` (cut from `main` at `d12f5c8`) into `main` with a merge commit (`1e036fd`, 2026-12-14), bringing 4 commits: the README's quick start rewritten for a fresh clone, with the Docker files' header comments, the ignore files, `.env.example` and the `app/insight_main.py` docstring brought into line (`25a0aab`), SYSTEM.md verified at it and the docs pages' asset hosts added to DATA-FLOW.md (`d0a5c12`), and two corrections to the README's Docker notes (`14e854c`, `3e6412f`). Before it, pull request #26 merged `sprint7/d6-merged` (cut from `main` at `71a8d74` with `--no-track` on 2026-12-07) into `main` with a merge commit (`d12f5c8`, 2026-12-07), bringing one commit, `4442636` (the docs that record pull request #25). Before it, pull request #25 merged `sprint7/d6-revisited` (cut from `main` at `78baf22` with `--no-track` on 2026-12-07) into `main` with a merge commit (`71a8d74`, 2026-12-07), bringing one commit, `8eea666` (the new signed D6 decision, [DECISIONS #58](DECISIONS.md#58-d6-revisited-a-second-bake-off-run-under-a-new-criteria-note-s4), and the docs that go with it). Before it, pull request #24 merged `sprint7/run1-result` (cut from `main` at `2128cd3` on 2026-12-06) into `main` with a merge commit (`78baf22`, 2026-12-06), bringing 3 commits: the docs that record pull request #23 and the first bake-off run (`74c6146`) and two fix-ups to them (`a7f4291`, `fa4f1b1`). Before it, pull request #23 merged `sprint7/phase1-harness` into `main` with a merge commit (`2128cd3`, 2026-12-02), bringing one commit, `d6f1093` (the docs that record pull request #22); `sprint7/phase1-harness` had been fast-forwarded locally from `f4d9758` to `main`'s `3605f7a` on 2026-12-02 (no file change) before it. Before it, pull request #22 merged `sprint7/phase1-harness` into `main` with a merge commit (`3605f7a`, 2026-12-02), bringing 3 commits: `b261ed4` (AMB-29 closed in the harness), `e8b76ca` (the freeze on gold v1.0) and the docs that record them and pull request #21 (`f4d9758`). `sprint7/phase1-harness` had been fast-forwarded locally from `1b62449` to `main`'s `626dca4` on 2026-12-02 before those three commits. Before it, pull request #21 merged `sprint7/phase1-harness` into `main` with a merge commit (`626dca4`, 2026-12-01), bringing one commit, `1b62449` (the docs that record pull request #20 and Phase 1 at 1 of 6). `sprint7/phase1-harness` had been fast-forwarded locally from `408c2ea` to `main`'s `29775cd` on 2026-12-01 before that commit. Before it, pull request #20 merged `sprint7/phase1-harness` into `main` with a merge commit (`29775cd`, 2026-12-01), bringing 2 commits: the gold set v1.0 (`6f6e3ad`) and the docs that record it and pull request #19 (`408c2ea`). `sprint7/phase1-harness` had been fast-forwarded locally from `ecd20ab` to `main`'s `f7bc409` on 2026-12-01 before those two commits. Before it, pull request #19 merged `sprint7/image-no-evaluation` (cut from `main` at `e2ef1ba` with `--no-track`) into `main` with a merge commit (`f7bc409`, 2026-11-28), bringing 2 commits: `fd6f127`, which leaves `app/evaluation/` out of the Docker image through `.dockerignore`, and the docs that record it and pull request #18 (`76f3c0a`). Before it, pull request #18 merged `sprint7/security-wrapper` (cut from `main` at `9aabbff` with `--no-track`) into `main` with a merge commit (`e2ef1ba`, 2026-11-28), bringing one commit, `85a0b12` (the docs that re-verify [SECURITY.md](SECURITY.md) and record pull request #17). Before it, pull request #17 merged `sprint7/h5a-merged` (cut from `main` at `0138099`) into `main` with a merge commit (`9aabbff`, 2026-11-28), bringing one commit, `a292b07` (the docs that record pull request #16 and H5a complete). Before it, pull request #16 merged `sprint7/phase1-harness` into `main` with a merge commit (`0138099`, 2026-11-28), bringing 2 commits: harness milestone H5a's frozen inputs, their hash file and the synthetic dev set (`a67178a`) and the docs that record them and pull request #15 (`ecd20ab`). `sprint7/phase1-harness` had been fast-forwarded locally to `d81e697` on 2026-11-28 before those two commits. Before it, pull request #15 merged `sprint7/demo-accepted` (cut from `main` at `bec15ec`) into `main` with a merge commit (`d81e697`, 2026-11-28), bringing one commit, `4d2650d` (the docs that record pull request #14 and the demo's acceptance). Before that, pull request #14 merged `sprint7/demo` into `main` with a merge commit (`bec15ec`, 2026-11-27), bringing 8 commits: the 6 that `sprint7/phase1-harness` holds after `631e658` (`e85c273` to `ef8b556`: the docs that record the plan to the first run, H5a's code, claim fidelity, the closed NEEDS-OWNER markers, the signed D6 criteria note S3 and a fix to the command line's context check), the fact-check demo (`1f6d793`) and its docs (`913c714`). `sprint7/demo` was cut from `sprint7/phase1-harness` at `ef8b556`, and `sprint7/phase1-harness` was cut from `main` at `c021e03`. Before it, pull request #13 merged one commit from `sprint7/phase1-harness`, `144fd66` (the docs that record pull request #12 and H4b on `main`), into `main` with a merge commit (`631e658`, 2026-11-14), and pull request #12 merged the branch into `main` with a merge commit (`efb1f03`, 2026-11-14), bringing 2 commits: H4b (`7f91130`: the machine sampler and the schedule entry point) and the docs that record H4b and pull request #11 (`8c0fd31`). Before that, pull request #11 merged one commit from the branch, `e97e13d` (the docs that record pull request #10 and H4a), into `main` with a merge commit (`b7ec04f`, 2026-11-10), and pull request #10 merged the branch into `main` with a merge commit (`0bd99d0`, 2026-11-10), bringing 3 commits: H4a (`ad6b79e`: the harness's gates, decision and report), the docs that record H4a and pull request #9 (`39e51d3`), and a commit that makes the harness's messages cite the signed D6 criteria note (`a97679c`). Earlier, pull request #9 merged one commit from the branch, `8a62a37` (the docs that record pull request #8), into `main` with a merge commit (`b2f32d1`), and pull request #8 merged the branch into `main` with a merge commit (`6534094`), bringing 10 commits: the D6 bake-off harness H1 to H3, a merge of `main` into the branch, three docs commits and three commits that correct stale notes. Before those, pull request #7 merged `sprint7/diarization-no-login` (the removal of the diarization service's Hugging Face login, cut from `main` at `4025199`) into `main` with a merge commit (`c86f0fc`), and before that, pull request #6 merged `sprint7/phase1-bakeoff-weights` (the record of the bake-off model-weight downloads, cut from `main` at `c021e03`) with a merge commit (`a16f72c`), and pull request #5 merged `sprint7/phase1-d5-deadline` (the D5 run deadline and the signed D6 criteria note, cut from `main` at `c021e03`) with a merge commit (`3a22ed2`). Pull request #4 merged `sprint7/phase1-gold-set` (the gold set v0.4, cut from `main` at `6e92898`) with a merge commit (`c021e03`). `sprint7/diarization-fix` (the diarization fix, cut from `main` at `6e92898`) was merged into `main` by pull request #3 with a merge commit (`4025199`). `sprint7/phase0-decisions` (the Phase 0 sign-off, cut from `main` at `49063bb`) was merged into `main` by pull request #2 with a merge commit (`6e92898`). Before it, `sprint7/doc-sync` (cut from `main` at `8fd3972`: the 2026-10-11 documentation sync, milestones M1 to M7, the project knowledge set, security and reliability fixes, the fixes the owner decided on 2026-10-17, the updates that followed and the pull-request review fix round, 72 commits), was merged into `main` by pull request #1 with a merge commit (`49063bb`). |
| `main` | Never commit to `main` directly. |
| Push | Never push without the owner's go-ahead. `sprint7/submission-record`, the current branch, was created with `--no-track`, so it has no upstream (`git rev-parse --abbrev-ref sprint7/submission-record@{upstream}` fails) and a bare `git push` stops with an error instead of pushing anywhere. Push it only with `git push origin sprint7/submission-record`, which does not set an upstream. `sprint7/submission-docs` has no upstream either; push it only with `git push origin sprint7/submission-docs`. `sprint7/d6-merged` was created with `--no-track` and has no upstream either; push it only with `git push origin sprint7/d6-merged`. `sprint7/d6-revisited` was created with `--no-track` and has no upstream either; push it only with `git push origin sprint7/d6-revisited`. `sprint7/run1-result` was created from the commit `2128cd3` and has no upstream either; push it only with `git push origin sprint7/run1-result`. `sprint7/phase1-harness` was created with `--no-track` and has no upstream either; push it only with `git push origin sprint7/phase1-harness`. `sprint7/image-no-evaluation` and `sprint7/security-wrapper` (both created with `--no-track`), `sprint7/h5a-merged`, `sprint7/demo` and `sprint7/demo-accepted` have no upstream either, and the same rule applies. The remote `sprint7/submission-docs` is at `3e6412f` (the local branch too), pushed for pull request #27, which merged it into `main` (`1e036fd`); the remote `sprint7/d6-merged` is at `4442636` (the local branch too), pushed for pull request #26, which merged it into `main` (`d12f5c8`); the remote `sprint7/d6-revisited` is at `8eea666` (the local branch too), pushed for pull request #25, which merged it into `main` (`71a8d74`); the remote `sprint7/run1-result` is at `fa4f1b1` (the local branch too), pushed for pull request #24, which merged it into `main` (`78baf22`); the remote `sprint7/security-wrapper` is at `85a0b12` (the local branch too), pushed for pull request #18, which merged it into `main` (`e2ef1ba`); the remote `sprint7/h5a-merged` is at `a292b07` (the local branch too), pushed for pull request #17, which merged it into `main` (`9aabbff`); the remote `sprint7/phase1-harness` is at `d6f1093`, pushed for pull request #23, which merged it into `main` (`2128cd3`), as it was pushed at `f4d9758` for pull request #22 (`3605f7a`), at `1b62449` for pull request #21 (`626dca4`), at `408c2ea` for pull request #20 (`29775cd`) and at `ecd20ab` for pull request #16 (`0138099`); the remote `sprint7/image-no-evaluation` is at `76f3c0a`, pushed for pull request #19, which merged it into `main` (`f7bc409`); the remote `sprint7/demo` is at `913c714`, pushed for pull request #14, which merged it into `main` (`bec15ec`); and the remote `sprint7/demo-accepted` is at `4d2650d`, pushed for pull request #15, which merged it into `main` (`d81e697`), so every commit reachable from `1e036fd`, which is `origin/main`, is pushed; the commit on `sprint7/submission-record` is not. |
| CI trigger | CI runs on a push to `main` and on a pull request into `main`, nothing else ([.github/workflows/test.yml](../.github/workflows/test.yml), lines 3-7). Until a pull request is open, nothing checks a branch except the local checks. |

The repository sits in a synced OneDrive folder, which sometimes causes `index.lock` collisions. If git starts fighting itself, pause the sync ([CLAUDE.md](../CLAUDE.md), *Working with this repo*).

## Local Python environment

### What `.venv` holds

`.venv` lives at the repository root and git ignores it ([.gitignore](../.gitignore)). It is built from the light stack only, as below. On the current development machine it now also holds heavy packages (among them torch 2.8.0, pyannote.audio 3.3.2, transformers 4.47.0, spaCy 3.8.16 and numpy) installed outside this recipe, so light-stack counts there are measured with those imports blocked:

| Package set | Source |
|---|---|
| FastAPI, Pydantic, SQLAlchemy, httpx, slowapi, fpdf, pytest | [requirements-insight.txt](../requirements-insight.txt) |
| `ruff==0.7.4`, `mypy==1.13.0` | the pins CI installs (test.yml, line 29) |
| `pre-commit==4.0.1` | the pin in [requirements-dev.txt](../requirements-dev.txt). The rest of that file is evaluation extras, which routine work does not need. |

The current `.venv` runs CPython 3.12.10 (`.venv/pyvenv.cfg`). CI tests on 3.10 and 3.11 and lints on 3.11 (test.yml, lines 21 and 62). Ruff targets `py310` ([pyproject.toml](../pyproject.toml), line 3), so code must run on 3.10. Commit `e55d46c` is an example of a 3.10 compatibility fix.

To rebuild `.venv`, use any CPython from 3.10 to 3.12:

```powershell
<python> -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements-insight.txt ruff==0.7.4 mypy==1.13.0 pre-commit==4.0.1
.venv\Scripts\python.exe -m pre_commit install
```

### Rules

- **Do not install `requirements.txt` for routine work.** It pulls the heavy ML stack: torch, torchaudio, transformers, pyannote.audio, openai-whisper, librosa, sentence-transformers and spaCy ([requirements.txt](../requirements.txt)). The whole test suite runs without it. Two items skip on the light stack, a 3-test module and one diarization check (see [Tests](#tests)). Ask the owner before installing it.
- **Run every tool as `.venv\Scripts\python.exe -m <tool>`.** A bare `python` or `pytest` on PATH may be a different interpreter that lacks the project's dependencies ([CLAUDE.md](../CLAUDE.md), *Working with this repo*). On some Windows machines, Application Control also blocks the unsigned `.exe` console-script launchers that pre-commit generates, while the venv's `python.exe` is not blocked (`7b25b3f`). `python.exe -m` avoids both problems.
- **Never open, read, print or search `.env`.** It holds live secrets and git ignores it. Take environment variable names and defaults from [app/insights/config/settings.py](../app/insights/config/settings.py), [app/agent_brain/config/settings.py](../app/agent_brain/config/settings.py) and [.env.example](../.env.example). Exclude `.env` from every search, for example `rg --glob '!.env'` or `grep --exclude=.env`.

## Tests

### The command

CI runs this command (test.yml, line 92, with `PYTHONPATH: .` at line 100):

```bash
pytest -v app/insights/tests/ app/agent_brain/tests/
```

Run it locally through the venv:

```powershell
.venv\Scripts\python.exe -m pytest -v app/insights/tests/ app/agent_brain/tests/
```

Locally it passes with or without `PYTHONPATH` set.

### Isolation

The suite never reads `.env` and never writes the repository's `data/`.
[app/conftest.py](../app/conftest.py), which pytest loads before any test
module, turns `load_dotenv()` into a no-op, stops both settings classes
reading an env file, and points the database and the default job folder at a
temporary directory that is removed when the run ends. A test that needs a
setting sets it with `monkeypatch`. `app/insights/tests/test_suite_isolation.py`
pins this (`8563572`).

### Current count

On the light stack, at `670b4de`: **1793 passed, 2 skipped**, measured on 2026-10-24 on `.venv` (CPython 3.12.10) with the heavy packages blocked from import, because this `.venv` now also holds them. The CI-equivalent run with `--ignore=app/insights/tests/test_model_load_concurrency.py` gives 1793 passed, 1 skipped.

The skips are `app/insights/tests/test_model_load_concurrency.py`, which holds 3 tests and calls `pytest.importorskip` on torch, transformers, soundfile, huggingface_hub and pyannote.audio at module level (lines 25-29), and `test_the_allowlisted_names_are_the_real_classes` in `app/insights/tests/test_diarization_service.py`, which skips itself without the heavy packages. The full reconciliation (1797 on the heavy stack, measured 2026-10-24) lives in [CLAUDE.md](../CLAUDE.md), section *One test lane*. Update it there, not here.

### Why a bare `pytest` at the root fails

| Invocation | pytest rootdir and config | Result |
|---|---|---|
| `pytest app/insights/tests/ app/agent_brain/tests/` | rootdir `app/`, config `app/pytest.ini` | 1793 passed, 2 skipped |
| `pytest` (no paths, from the root) | rootdir is the repository root. The config is `pyproject.toml`, which has no pytest settings, so `app/pytest.ini` (`testpaths = app/insights/tests`) does not apply. | pytest walks the whole tree, collects the legacy `tests/` folder and stops: `Interrupted: 2 errors during collection` |

The two errors come from the legacy folder. `tests/test_diarization.py` imports `app.services.diarization_service`, which needs `soundfile`. `tests/test_diarization_load.py` imports `huggingface_hub`. The light stack includes neither. Always pass the two paths.

CI job logs cannot be read without repository admin rights. The workflow surfaces failures as annotations instead; see [CLAUDE.md](../CLAUDE.md), *CI pipeline notes*. Rules for heavy services (mock anything that imports an ML library or loads a model artifact) are in [CLAUDE.md](../CLAUDE.md), *Testing requirements*.

### The bake-off harness tests

The D6 bake-off harness (`app/evaluation/bakeoff/`), the fact-check demo (`app/evaluation/demo/`) and their tests (`app/evaluation/tests/`) sit outside CI's pytest and mypy paths ([.github/workflows/test.yml](../.github/workflows/test.yml); for the harness, [D6-CRITERIA-NOTE-S2.md](D6-CRITERIA-NOTE-S2.md) section 11 item 9); CI's `ruff check .` lints them. These local runs are the only test evidence for the harness and the demo:

```powershell
.venv\Scripts\python.exe -m pytest app/evaluation/tests -q -p no:cacheprovider
.venv\Scripts\python.exe -m ruff check app/evaluation
.venv\Scripts\python.exe -m ruff format --check app/evaluation
.venv\Scripts\python.exe -m mypy --python-version 3.10 app/evaluation/bakeoff
.venv\Scripts\python.exe -m mypy --python-version 3.10 app/evaluation/demo
```

At `e8b76ca` (2026-12-02, `.venv`) the tests gave 6184 passed and 3 skipped, as at `6f6e3ad` and `b261ed4`; at `b261ed4` both ruff commands were clean and mypy found no issues in the 22 harness and the 4 demo source files, and `e8b76ca` adds no Python; after it, up to `1e036fd`, the only file under `app/` that changes is `app/insight_main.py`, whose docstring `25a0aab` rewrites, outside the harness and demo paths. With `app/evaluation/gold/v1.0/` present at `f7bc409`, the folder that `6f6e3ad` then committed (2026-12-01, `.venv`), the tests gave the same 6184 passed and 3 skipped, both ruff commands were clean, and mypy found no issues in the 22 harness and the 4 demo source files; WSL was not run. At `a67178a` (2026-11-28, `.venv`, CPython 3.12.10) the tests gave 6184 passed and 3 skipped: two tests need a symlink and one needs a directory name that ends in a space, which the development machine does not allow. The skip that waited for the committed frozen inputs is gone: `test_hygiene.py::test_the_committed_frozen_inputs_verify` now checks them against their hash file. Both ruff commands were clean (67 files already formatted), and mypy found no issues in the 22 harness and the 4 demo source files. On WSL with Python 3.11.17 the same tests gave 6180 passed and 7 skipped: all seven are f-string tests that need Python 3.12 (PEP 701). At `1f6d793` (2026-11-27) they gave 6183 passed and 4 skipped (commit message). The figures below are the earlier ones.

At `efb1f03` (2026-11-14, `.venv`, CPython 3.12.10; its `app/` equals `7f91130`'s) they gave 4877 passed and 3 skipped: two tests need a symlink and one needs a directory name that ends in a space, which the development machine does not allow. That is 421 more passes than the 4456 at `0bd99d0`, from the tests H4b added. Both ruff commands were clean (48 files already formatted), and mypy found no issues in 18 source files. On WSL with Python 3.11.17 the same tests gave 4873 passed and 7 skipped: all seven are f-string tests that need Python 3.12 (PEP 701), and the three tests skipped locally run there. With every outbound socket call patched to fail, the `.venv` run at `7f91130` gave 4877 passed and made no socket call.

The frozen inputs in `app/evaluation/frozen/` are hashed over their LF bytes in `INPUTS.sha256`, which the command line's `freeze inputs` writes, and one hygiene test checks the committed files against it. `.gitattributes` keeps LF line ends in `app/evaluation/frozen/` and `app/evaluation/devset/`, so a hand `sha256sum -c INPUTS.sha256` run in `app/evaluation/frozen/` also matches on a Windows checkout. A changed byte in any of the seven hashed files needs a new review by the project owner and a new freeze. The folder also holds the freeze on gold (`e8b76ca`): `cap-sessions.json` and `EXPECTED-FREEZE.json`, which `freeze gold` writes from gold v1.0 and the inputs and which `INPUTS.sha256` does not cover. `freeze gold --check-only` rebuilds them and compares them byte for byte, and a changed input or a new gold version needs new freeze files ([app/evaluation/frozen/README.md](../app/evaluation/frozen/README.md)).

## Lint and types

| Check | Local command | In CI? |
|---|---|---|
| Ruff lint | `.venv\Scripts\python.exe -m ruff check .` | Yes (test.yml, line 32) |
| Ruff format | `.venv\Scripts\python.exe -m ruff format --check .` | No. The `ruff-format` pre-commit hook enforces it. |
| Mypy | `.venv\Scripts\python.exe -m mypy --ignore-missing-imports --check-untyped-defs app/insights/ app/agent_brain/ app/utils/ app/security/` | Yes, as a hard gate (test.yml, line 35; made required in `a094120`; `app/utils/` and `app/security/` added after `2966527`) |
| Gitleaks | Runs through the pre-commit hook (see below) | Yes, as `gitleaks dir . --no-banner --redact`, a scan of the working tree (test.yml, line 54). CI installs gitleaks only after checking the archive against the release checksums (lines 37-48; `c661bad`). |

Tool versions are pinned: ruff 0.7.4 and mypy 1.13.0 in CI (test.yml, line 29), and ruff v0.7.4 in the hook config.

Configuration lives in [pyproject.toml](../pyproject.toml):

- **Ruff:** line length 120, target `py310`, rule sets E, F, I, B and UP, with `B008` ignored for the FastAPI `Depends` idiom. It excludes `.venv`, `samples`, `DOCS`, `data`, `tmp`, `uploads` and `outputs` (lines 1-9).
- **Mypy:** pydantic plugin, `ignore_missing_imports`, `check_untyped_defs`. Test directories are excluded (lines 11-18).

At `dbae452` (2026-10-17): the tests gave 1730 passed and 1 skipped, ruff reported "All checks passed!" with 207 files already formatted, and mypy over `app/insights/` and `app/agent_brain/` found no issues in 84 source files. The wider gate, which adds `app/utils/` and `app/security/` (99 source files), ran clean in the local Python 3.12 venv, first at `2966527` just before the gate was committed and last with site packages at `e4398b1` (commit message); at `9887e0b` and `670b4de` it ran clean with `--no-site-packages`, and in CI run 39119444804 at `6aa8990` (lint job: Python 3.11, `requirements-insight.txt`, mypy 1.13.0). Local runs with `--python-version 3.10` and `3.11` plus `--no-site-packages` were also clean, but they skip installed third-party packages, so they are weaker than CI and not equivalent to it.

## Pre-commit hooks

`.venv\Scripts\python.exe -m pre_commit install` writes `.git/hooks/pre-commit`. That hook calls the venv's `python.exe -m pre_commit`. The hooks run in this order ([.pre-commit-config.yaml](../.pre-commit-config.yaml)):

| Hook | Source | What it does | Edits files? |
|---|---|---|---|
| `ruff` | ruff-pre-commit v0.7.4 | `ruff check --force-exclude --fix` on Python, stub and notebook files | Yes (auto-fix) |
| `ruff-format` | ruff-pre-commit v0.7.4 | `ruff format --force-exclude` on the same files | Yes |
| `trailing-whitespace` | `repo: local`, pre-commit-hooks 5.0.0 | Trims trailing whitespace in text files | Yes |
| `end-of-file-fixer` | `repo: local`, pre-commit-hooks 5.0.0 | Makes each text file empty or end with exactly one newline | Yes |
| `check-merge-conflict` | `repo: local`, pre-commit-hooks 5.0.0 | Flags conflict markers. As upstream, it only checks while a merge is in progress (`7b25b3f`). | No |
| `gitleaks` | gitleaks v8.21.2 | `gitleaks protect --verbose --redact --staged`, a secret scan of the staged changes | No |

### Why there is a `repo: local` block

On some machines, Windows Application Control blocks the unsigned `.exe` console-script launchers that pre-commit generates for the remote pre-commit-hooks repository. Two commits, `dc03a44` and `2350738`, had to skip these three checks before the fix. Commit `7b25b3f` moved them into a `repo: local` block, which uses `entry: python -m pre_commit_hooks.<module>`, `language: python` and `additional_dependencies: [pre-commit-hooks==5.0.0]`. Ids, names, descriptions, file types and stages match the upstream v5.0.0 manifest; the entry is what changed (config lines 11-40).

The config says to bump `pre-commit-hooks==5.0.0` by hand in that block, not through `pre-commit autoupdate` (line 15).

### Hook rules

- **Never use `--no-verify`.** When a hook fails, fix the cause.
- **Re-stage auto-fixed files.** When `ruff`, `ruff-format`, `trailing-whitespace` or `end-of-file-fixer` change a file, the commit stops. Review the change, `git add` those exact paths again and commit again.
- **A hook that cannot run** may be skipped by id (`SKIP=<id>`) only with the owner's explicit approval. Before skipping it, run the same check by hand on exactly the staged files, and say so in the commit message. `dc03a44` and `2350738` skipped the three hygiene checks this way, and `7b25b3f` then removed that cause. Since 2026-10-30, Windows Application Control on the development machine has blocked the gitleaks hook's binary, so commits made on the development machine from `be42d0d` on skip `gitleaks`; up to `144fd66` their messages do not say so. The owner's standing approval covers that skip once the same scan (gitleaks 8.21.2 `git --pre-commit --redact --staged`, the current form of the hook's `protect --redact --staged`) has run in WSL on the staged files and found no leaks. From 2026-11-15 on, every such commit carries this line in its message: `gitleaks hook skipped (SKIP=gitleaks): Windows Application Control blocks the hook binary; the same scan (gitleaks 8.21.2, --pre-commit --redact --staged) ran in WSL on the staged files: no leaks`.
- **Run every hook on demand:** `.venv\Scripts\python.exe -m pre_commit run --all-files`.

## Commits

### Message format

Use a conventional prefix, `type(scope): summary`, in plain words that describe the effect:

| Type | Use for | Example |
|---|---|---|
| `fix` | A behaviour fix | `9aff207 fix(factcheck): bad provider replies never become verdicts or 500s` |
| `feat` | New behaviour | `f619f7d feat(pipeline): wire the Java callback + min_confidence filter (L5-2)` |
| `test` | Tests only | `ff84664 test(db): pin what create_all() can and cannot change` |
| `refactor` | Shape change, same behaviour | `404de5b refactor(extraction): vocabulary tables keyed by language (N4b-1 Phase 1)` |
| `perf` | Speed, same output | `706d80d perf(alignment): bound _best_asr_for_window below as well (E3 completion)` |
| `docs` | Documentation | `793e02e docs(sprint7): record M4 as done; promote M5; refresh test counts` |
| `chore` / `ci` / `style` | Tooling, CI, formatting | `7b25b3f chore(pre-commit): run the pre-commit-hooks checks through python -m` |

The body says what was wrong, what changed, which tests pin it, the red-check result and the full-suite count. `c1b35d9`, `9aff207` and `8e51a94` follow this pattern.

### Staging and content rules

- **Stage explicit paths only:** `git add <path> <path>`. Never use `git add .` or `git add -A`: `git add .` once staged the whole `.venv`, more than 10,000 files ([CLAUDE.md](../CLAUDE.md), *Working with this repo*). Check `git status --short` before staging and `git diff --cached --stat` before committing.
- **Keep docs separate from code.** First commit the fix, then a separate `docs(sprint7)` commit that records it. M1 went `c1b35d9` then `b1054be`, M2 went `9aff207` then `b370390`, M4 went `8e51a94` then `793e02e`, and M5 went `1dbfac7` then `10b0039`. A docs commit may correct a docstring but never changes behaviour (`3d970bf`).
- **Never commit these untracked files** unless the owner says so: `AGENTS.md`, `postman/`, `.postman/` and `VoiceIQ-Manual-Test-Guide.pdf` (`git status` at `dbae452`).
- **Never commit ignored material:** `.env`, `.venv/`, `data/`, `*.db`, logs, uploads and archives such as `*.zip` ([.gitignore](../.gitignore)).

## The milestone loop

Each Sprint 7 prerequisite fix is one milestone: the smallest first, and only fixes that need no pending decision ([FACT-CHECK-AGENT-STATUS.md](FACT-CHECK-AGENT-STATUS.md), *In progress*). M1 to M6 followed this loop; M6 landed in one batch with security fixes and shares their docs commit. M7 (keyword rules match whole words only), a tech-debt fix that came after the prerequisites, followed the same loop (`dbae452`). The fixes the owner decided on 2026-10-17 landed as small commits under the size rule below, one per decision that needed code (`dc97a84` to `45a5b22`; [DECISIONS.md](DECISIONS.md) #34 to #49; #33 was recorded without code). Phase 0 is complete (2026-10-19) and Phase 1 is under way: the D6 bake-off harness is built in milestones, H1 to H3 are done and merged, H4 was split into H4a and H4b, H4a is done and merged (`ad6b79e`, pull request #10), H4b is done and merged (`7f91130`, pull request #12), and H5 is split in three parts: H5a is done and merged (its code `feee39a` by pull request #14, its frozen inputs `a67178a` by pull request #16), H5b is complete: gold v1.0 is frozen in `6f6e3ad` and merged by pull request #20 (`29775cd`), AMB-29 is ruled and closed in the harness (`b261ed4`), and the cap sessions and the expected freeze hashes are frozen on gold v1.0 (`e8b76ca`), and the first real bake-off run ran on the night of 2026-12-02; its report (2026-12-06) pins nothing under rule 5, and the new signed D6 decision that the senior sponsor's rule 5 choice of 2026-12-06 (option (b)) called for ([DECISIONS.md](DECISIONS.md) #57) was taken on 2026-12-07 ([DECISIONS #58](DECISIONS.md#58-d6-revisited-a-second-bake-off-run-under-a-new-criteria-note-s4); `8eea666`, merged by pull request #25, `71a8d74`): a second bake-off run with Qwen3-4B and Qwen3.5-4B only (Qwen3-8B dropped), on prompts redeveloped on non-gold synthetic material only and gated on a fresh sealed held-out set in place of gold v1.0, under criteria note S4, still to be signed before any held-out row reaches a model; and H5c follows ([FACT-CHECK-AGENT-STATUS.md](FACT-CHECK-AGENT-STATUS.md), *Next milestone*).

| Step | What happens | Evidence |
|---|---|---|
| 1. Plan | Set the scope, the files, the tests and the acceptance evidence. Record them under *Next milestone* and *Acceptance evidence* in the status doc. Implementation starts only after the owner approves the plan. | Status doc, *Next milestone* and *Acceptance evidence* |
| 2. Red-check | Write the new tests first and run them against the current code. They must fail for the stated reason, apart from deliberate controls that pin behaviour that must not change. Record the counts. | `c1b35d9`: 10 of 14 fail. `9aff207`: 212 failed, 11 controls passed. `8e51a94`: 25 failed, 10 at-bound controls passed. `1dbfac7`: 352 of 433 fail against the previous detector. `dc9caf3`: `UnicodeEncodeError` and `PDF_FAILED` before the fix. |
| 3. Implement | Make the smallest change that turns the tests green. Follow the rules in [CLAUDE.md](../CLAUDE.md): the engineering standards, the Sprint 7 hard constraints (for example, v1 is frozen) and, under *Testing requirements*, no heavy imports at the orchestrator's module scope. | `9aff207`: "no v1 model or literal changes" |
| 4. Verify | In one session: the full light suite, ruff check, ruff format check and mypy, all as in [Before every commit](#before-every-commit). Record the new test count. | Full-suite counts in each fix commit body up to M5 (`1dbfac7`); from M6 on, in the docs commit that records each batch (`42382db`, `2966527`) and in [FACT-CHECK-AGENT-STATUS.md](FACT-CHECK-AGENT-STATUS.md), *Completed* |
| 5. Adversarial review | An independent review pass tries to break the change, looking for secrets or URLs in logs, new 500 paths, missed input shapes and contract drift. Fix every valid finding, with its own red-checked test. Before any push that touches auth, secrets or external calls, run `/security-review` ([CLAUDE.md](../CLAUDE.md), *Style for AI assistants*). | `cedfe96` is a review finding on `c1b35d9` |
| 6. Checkpoint | Commit the code, then commit the docs (no push). Report the evidence to the owner and stop. The next milestone starts on the owner's approval. | Docs commits "record Mn as done; promote Mn+1" |

**Size rule** (project owner, 2026-10-16): if a milestone or a security fix grows past roughly twice its planned size, or needs a second rework round after review, stop and ask the owner before continuing ([DECISIONS #27](DECISIONS.md#27-size-rule-for-milestones-and-security-fixes)).

## Writing docs in a public repository

The repository is public. Everything committed must be safe to publish:

- Name roles, never people. No author names, usernames, or links that contain a username. (Exception, by owner decision: the repository URL in CLAUDE.md stays.)
- No quotes from internal messages, chats or voice notes.
- No internal URLs, hostnames, credentials or secrets of any kind.
- Describe security limitations in general terms only. The detailed gap list with severities is tracked privately. [SECURITY.md](SECURITY.md) is the public view.
- Decision status lives only in the register, [FACTCHECK-AGENT-PHASE-0.md §1](FACTCHECK-AGENT-PHASE-0.md#1-decision-register). Link to it; never copy it.
- Each knowledge doc starts with `Last verified: <date>, <commit>`. Re-verify the doc against code, tests and git before changing that line. Take every count from git at write time.

## What to update after each milestone

| Doc | Update it when |
|---|---|
| [FACT-CHECK-AGENT-STATUS.md](FACT-CHECK-AGENT-STATUS.md) | Every milestone. Move the milestone to *Completed* with its commit and test evidence, promote the next one, and refresh the date and branch rows. The doc says to update it with every milestone (lines 10-11). |
| [FACTCHECK-AGENT-PHASE-0.md §1](FACTCHECK-AGENT-PHASE-0.md#1-decision-register) | The owner signs or changes a decision. This is the only place decision status is written. |
| [DATA-FLOW.md](DATA-FLOW.md) | Anything about data leaving the host changes: an external call is added or removed, a destination changes, or what is sent or logged changes. `b1054be` and `2350738` updated it alongside M1 and M3. |
| [CLAUDE.md](../CLAUDE.md) and [README.md](../README.md) test counts | The test count changes. Re-measure with the CI command, then update the *One test lane* table in CLAUDE.md and the test line in README.md (line 34). The heavy figure is the light passed figure plus 4: the 3-test model-loading module and the heavy-only diarization check. `b370390`, `2350738` and `793e02e` did this. |
| [DECISIONS.md](DECISIONS.md) | A decision is signed in the register, or a decision is implemented. Pending items stay listed as open, with links to the register and the status doc. |
| [WORKFLOW.md](WORKFLOW.md) | Branch, environment, CI, hook or commit practice changes: [test.yml](../.github/workflows/test.yml), [.pre-commit-config.yaml](../.pre-commit-config.yaml), [pyproject.toml](../pyproject.toml), [app/pytest.ini](../app/pytest.ini) or a `requirements*.txt` file. |
| [CHANGES.md](CHANGES.md) | Every milestone. Add the new commits and refresh the counts from git. |
| [EXPLANATION.md](EXPLANATION.md) | Something a business reader would notice in the example call changes: a stage, an output, or how a failure degrades. |
| [FEATURES.md](FEATURES.md) | A user-visible capability is added, removed or behaves differently: a route, a response field or an opt-in flag. |
| [SECURITY.md](SECURITY.md) | A control is added or changed, or a known limitation opens or closes. Use general terms only; the detail is tracked privately. |
| [ARCHITECTURE.md](ARCHITECTURE.md) | A package, a route, a module boundary, a fault boundary or a data store changes, or a Sprint 7 part moves from planned to built. |
| [SYSTEM.md](SYSTEM.md) | How the service runs changes: entry points, the Docker image, settings and environment variables, data stores, external services, logging or CI. |
| [CONTEXT.md](CONTEXT.md) | The project's phase, scope or open blockers change. |
| [00-index.md](00-index.md) | A maintained doc is added, renamed or retired. Update the *Current documents* table. |
