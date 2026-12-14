# Fact-Check Agent — Live Status

Owner: engineering · Status: **Phase 0 complete; Phase 1 in progress** · Created: 2026-10-11 · Updated: 2026-12-14

- **Phase 0 (contract and scope lock):** complete, signed 2026-10-19.
- **Phase 1 (model bake-off):** in progress. Gold set v1.0 is frozen; the first bake-off run (night of 2026-12-02) pinned nothing ([DECISIONS #57](DECISIONS.md#57-first-d6-bake-off-run-nothing-pinned-d6-to-be-revisited)).
- **Next:** criteria note S4, still to be signed, with the fresh sealed held-out set and the redeveloped prompts it fixes; then a second bake-off run under it ([DECISIONS #58](DECISIONS.md#58-d6-revisited-a-second-bake-off-run-under-a-new-criteria-note-s4)).
- **Phases 2 to 7:** not started; no fact-check agent application code exists yet (the fact-check demo, accepted by the project owner on 2026-11-28, is evaluation tooling).

The one place that says where Sprint 7 stands. Update it with every
milestone. Decision status is **not** kept here — it lives only in the
register, [`FACTCHECK-AGENT-PHASE-0.md` §1](FACTCHECK-AGENT-PHASE-0.md#1-decision-register).
Source plan: `VoiceIQ_Fact_Check_Agent_Implementation_Plan.pdf` v1.1
(2026-09-04, historical; not edited).

---

## Current status

| | |
|---|---|
| Date | 2026-12-14 |
| Branch | `main` @ `1e036fd` (as of 2026-12-14; pull request #1 merged `sprint7/doc-sync` at `49063bb`: M1 at `c1b35d9` + `cedfe96`; M2 at `9aff207`; M3 at `dc03a44`; M4 at `8e51a94`; M5 at `1dbfac7`; M6 at `dc9caf3`; M7 at `dbae452`; pull-request review fix round at `8563572`, `efdd1a9`, `ee2e15b`); the Phase 0 sign-off is recorded on `sprint7/phase0-decisions`, merged by pull request #2 (`6e92898`); the diarization fix (`9887e0b`) was merged by pull request #3 (`4025199`); the gold set v0.4 (`d7071b2`) by pull request #4 (`c021e03`); the D5 run deadline and the signed D6 criteria note S1 and S2 (`420f659`, `ed6792c`) by pull request #5 (`3a22ed2`); the bake-off model-weight record (`be42d0d`) by pull request #6 (`a16f72c`); the removal of diarization's Hugging Face login (`670b4de`, `551fc85`) by pull request #7 (`c86f0fc`); the D6 bake-off harness H1 to H3 (`fb4a5d8`, `91d8289`, `cf874ee`), with three docs commits (`911ddb1`, `86fd358`, `0ea4ddd`) and three commits that correct stale notes (`3059a59`, `962e0da`, `247d8a1`), by pull request #8 (`6534094`), from `sprint7/phase1-harness`, cut from `main` at `c021e03` with `main` at `c86f0fc` merged in (`cbc3e2f`); the docs commit that records pull request #8 (`8a62a37`) by pull request #9 (`b2f32d1`), from the same branch; harness milestone H4a (`ad6b79e`), the docs commit that records H4a and pull request #9 (`39e51d3`), and the commit that makes the harness messages cite the signed D6 criteria note (`a97679c`), by pull request #10 (`0bd99d0`), from the same branch; the docs commit that records pull request #10 and H4a (`e97e13d`) by pull request #11 (`b7ec04f`), from the same branch; harness milestone H4b (`7f91130`) and the docs commit that records H4b and pull request #11 (`8c0fd31`) by pull request #12 (`efb1f03`), from the same branch; the docs commit that records pull request #12 and H4b on `main` (`144fd66`) by pull request #13 (`631e658`), from the same branch; and the eight commits after `631e658` by pull request #14 (`bec15ec`, 2026-11-27), from `sprint7/demo` (cut from `sprint7/phase1-harness` at `ef8b556`): the six harness-branch commits `e85c273` to `ef8b556` (the docs that record the plan to the first run, H5a's code, claim fidelity (AMB-4), the closed NEEDS-OWNER markers, the signed D6 criteria note S3 and a fix to the command line's context check), the fact-check demo (`1f6d793`) and its docs (`913c714`). Its three CI checks passed (lint, types and secrets; unit tests on 3.10 and 3.11). The docs commit that records pull request #14 on `main` and the demo's acceptance (`4d2650d`) was merged by pull request #15 (`d81e697`, 2026-11-28), from `sprint7/demo-accepted`, cut from `main` at `bec15ec`; its three CI checks passed. Harness milestone H5a's frozen inputs, their hash file and the synthetic dev set (`a67178a`) and the docs commit that records them and pull request #15 (`ecd20ab`) were merged by pull request #16 (`0138099`, 2026-11-28), from `sprint7/phase1-harness`; a security review of the range before it found nothing, and its three CI checks passed. The docs commit that records pull request #16 on `main` and H5a complete (`a292b07`) was merged by pull request #17 (`9aabbff`, 2026-11-28), from `sprint7/h5a-merged`, cut from `main` at `0138099`; its three CI checks passed. The docs commit that records pull request #17 and re-verifies [SECURITY.md](SECURITY.md) at `9aabbff`, with its new control 18 for the bake-off harness output (`85a0b12`), was merged by pull request #18 (`e2ef1ba`, 2026-11-28), from `sprint7/security-wrapper`, cut from `main` at `9aabbff` with `--no-track`; its three CI checks passed. The commit that leaves `app/evaluation/` out of the Docker image through `.dockerignore` (`fd6f127`) and the docs commit that records it and pull request #18 (`76f3c0a`) were merged by pull request #19 (`f7bc409`, 2026-11-28), from `sprint7/image-no-evaluation`, cut from `main` at `e2ef1ba` with `--no-track` on 2026-11-28. The gold set v1.0 (`6f6e3ad`, 2026-12-01) and the docs commit that records it and pull request #19 (`408c2ea`) were merged by pull request #20 (`29775cd`, 2026-12-01), from `sprint7/phase1-harness`, fast-forwarded locally from `ecd20ab` to `f7bc409` on 2026-12-01 and pushed the same day; its three CI checks passed. `sprint7/phase1-harness` was then fast-forwarded locally from `408c2ea` to `29775cd` for the docs commit that records pull request #20 (`1b62449`), which was merged by pull request #21 (`626dca4`, 2026-12-01), from `sprint7/phase1-harness`; its three CI checks passed. On 2026-12-02 `sprint7/phase1-harness` was fast-forwarded locally from `1b62449` to `626dca4` (no file change) for `b261ed4`, which closes AMB-29 in the harness, `e8b76ca`, the freeze on gold v1.0 (see *Completed*), and the docs commit that records them and pull request #21 (`f4d9758`), which were merged by pull request #22 (`3605f7a`, 2026-12-02), from `sprint7/phase1-harness`; its three CI checks passed. `sprint7/phase1-harness` was then fast-forwarded locally from `f4d9758` to `3605f7a` (no file change) for the docs commit that records pull request #22 (`d6f1093`), which pull request #23 merged into `main` (`2128cd3`, 2026-12-02). The three docs commits that record the first bake-off run (`74c6146` and its fix-ups `a7f4291` and `fa4f1b1`) were merged by pull request #24 (`78baf22`, 2026-12-06), from `sprint7/run1-result`, cut from `main` at `2128cd3`; its three CI checks passed. The commit that adds [DECISIONS #58](DECISIONS.md#58-d6-revisited-a-second-bake-off-run-under-a-new-criteria-note-s4), the new signed D6 decision, and the docs that go with it (`8eea666`) was merged by pull request #25 (`71a8d74`, 2026-12-07), from `sprint7/d6-revisited`, cut from `main` at `78baf22` with `--no-track`; its three CI checks passed. The docs commit that records pull request #25 (`4442636`) was merged by pull request #26 (`d12f5c8`, 2026-12-07), from `sprint7/d6-merged`, cut from `main` at `71a8d74` with `--no-track`; its three CI checks passed. The four commits that rewrite the README's quick start for a fresh clone, verify SYSTEM.md, add the docs pages' asset hosts to DATA-FLOW.md and correct the README's Docker notes (`25a0aab`, `d0a5c12`, `14e854c`, `3e6412f`; under `app/`, only the docstring of `app/insight_main.py` changes) were merged by pull request #27 (`1e036fd`, 2026-12-14), from `sprint7/submission-docs`, cut from `main` at `d12f5c8` with no upstream; its three CI checks passed. The docs commit that records pull requests #26 and #27, adds the README's *Project status* section, makes DOCS/00-index.md a start page and adds a short summary at the top of this status doc is on `sprint7/submission-record`, cut from `main` at `1e036fd` with `--no-track`. The remote branches `sprint7/demo` (`913c714`), `sprint7/demo-accepted` (`4d2650d`), `sprint7/h5a-merged` (`a292b07`), `sprint7/security-wrapper` (`85a0b12`), `sprint7/image-no-evaluation` (`76f3c0a`), `sprint7/phase1-harness` (`d6f1093`), `sprint7/run1-result` (`fa4f1b1`), `sprint7/d6-revisited` (`8eea666`), `sprint7/d6-merged` (`4442636`) and `sprint7/submission-docs` (`3e6412f`) still exist. |
| Current phase | **Phase 0 — Contract and scope lock: complete** (signed 2026-10-19). **Phase 1 — model bake-off: in progress.** The gold set is frozen as v1.0 (200 items, `6f6e3ad`) and on `main` since pull request #20 (`29775cd`); on 2026-12-01 the project owner confirmed that it meets the first Phase 1 item in *Acceptance evidence*, which completes Phase 1's first plan bullet (1 of 6). The bake-off harness has milestones H1 to H4b on `main` (H4b merged by pull request #12, `efb1f03`) and H5a complete and on `main` (its code since pull request #14, `bec15ec`; its frozen inputs, their hash file and the synthetic dev set, `a67178a`, since pull request #16, `0138099`), and H5b, the freeze on gold v1.0, complete: the real requests counted, AMB-29 ruled on 2026-12-01 (a context of 17,408 tokens for every candidate) and closed in the harness (`b261ed4`), and the cap sessions and expected freeze hashes frozen (`e8b76ca`, 2026-12-02; on `main` since pull request #22, `3605f7a`). The first real bake-off run ran on the night of 2026-12-02, after the run's entry config and the pre-run checklist; its report (2026-12-06) pins nothing under rule 5, and on 2026-12-06 the project owner, as senior sponsor, chose to revisit D6 by a new signed decision, with no runtime pin ([DECISIONS #57](DECISIONS.md#57-first-d6-bake-off-run-nothing-pinned-d6-to-be-revisited)). On 2026-12-07 the project owner, as senior sponsor, took that decision ([DECISIONS #58](DECISIONS.md#58-d6-revisited-a-second-bake-off-run-under-a-new-criteria-note-s4); `8eea666`, on `main` since pull request #25, `71a8d74`): nothing pinned now, and a second bake-off run with Qwen3-4B and Qwen3.5-4B only (Qwen3-8B dropped), on prompts redeveloped on non-gold synthetic material only, gated on a fresh sealed held-out set in place of gold v1.0. Next come criteria note S4, signed by commit before any held-out row reaches a model, with the held-out set and the prompts it fixes, and then the second run; any later run first stops the WSL VM swapping. A demo on synthetic transcripts, on a model that is not pinned (`1f6d793`), is on `main` too, and the project owner accepted it on 2026-11-28. Phases 2–7 not started. No Sprint 7 application code exists: the harness and the demo are evaluation tooling under `app/evaluation/`, not application code (the harness's place is set in [D6-CRITERIA-NOTE-S2.md](D6-CRITERIA-NOTE-S2.md) section 11 item 9; the demo sits beside it). |
| Overall progress | **6.94 %** |

**How the percentage is computed** — countable plan deliverables only. Each
phase's bullets are its "Implementation work" plus "Exit deliverables" items
in the plan; a drafted-but-unsigned item counts as not done; infrastructure
that predates Sprint 7 counts as reusable, not done.

```
overall = Σ_phase (effort_weight / Σ effort_weight) × (bullets done / bullets total)

weights (weeks, plan estimates):  P0 0.5 · P1 2 · P2 1 · P3 1.5 · P4 2 · P5 2 · P6 1.5 · P7 1.5  = 12.0
done / total:                     P0 10/10 · P1 1/6 · P2–P7 0 of 42                              = 11/58

overall = (0.5 / 12.0) × (10 / 10) + (2 / 12.0) × (1 / 6) = 1/24 + 1/36 = 5/72 = 0.0694 → 6.94 %
```

Other countable measures: the 10 original register decisions are all
signed, and D3b, D10-T and U1–U10 were added and signed; Phase 0 exit
deliverables approved **3 / 3**. Some values are still open (see
*Blockers*); none blocked the start of Phase 1 or the first bake-off run,
and the earliest phase any of them names is Phase 2. Prerequisite fixes (such
as M1) are not plan deliverables and do not move the percentage. Of
Phase 1's 6 countable bullets (4 implementation-work and 2
exit-deliverable), one is done: gold v1.0 (`6f6e3ad`, merged by pull
request #20, `29775cd`) completes the first implementation-work bullet
of plan v1.1, to build and freeze the evaluation set. On 2026-12-01 the
project owner confirmed that it meets the first item in *Acceptance
evidence* (the gold set frozen and versioned, with its intra-rater
agreement reported), so Phase 1 stands at 1 of 6 and the figure is
6.94 %. The rest of the Phase 1 work so far (harness milestones H1 to
H3, H4a, H4b, H5a and H5b, with the gold freeze and the first real
run, and the demo) completes no other bullet: H5 is not finished,
and the first bake-off run (2026-12-02) pinned no model (its report,
2026-12-06, falls under rule 5). The demo moves nothing because it
is not the bake-off: it pins no model and measures no verdict quality.

## Completed

Verified against the repository on 2026-12-14 (`1e036fd`).

- **Phase 1 work so far** (one Phase 1 bullet is done, by gold v1.0;
  see *How the percentage is computed*):
  - **D6 revisited** (2026-12-07): the project owner, as senior
    sponsor, took the new signed D6 decision that rule 5 option (b)
    calls for
    ([DECISIONS #58](DECISIONS.md#58-d6-revisited-a-second-bake-off-run-under-a-new-criteria-note-s4)).
    Nothing is pinned now, and no runtime pin is set. A second bake-off
    run has two candidates, Qwen3-4B and Qwen3.5-4B (Qwen3-8B dropped),
    on prompts redeveloped on non-gold synthetic material only, and is
    gated on a fresh sealed held-out set in place of gold v1.0, which
    stays sealed. Every gate threshold, the model share, the score and
    the literal margin test are kept; the margin in criteria note S4
    governs that run. S4, still to be signed by commit in the senior
    sponsor role before any held-out row reaches a model, also fixes
    the layer for gate S and Layer B routing: the system boundary if a
    scope step is ruled on and frozen before then, otherwise model
    output only. Phase 2 may proceed with Phase 1 not complete. The
    signature is the commit that adds the entry (`8eea666`), made in
    the senior sponsor role; pull request #25 (`71a8d74`) merged it
    into `main` on 2026-12-07, after its three CI checks passed.
  - **The first real bake-off run and its report** (2026-12-02 to
    2026-12-06). Neither the run nor the report is in the repository,
    so they cannot be checked from git; the report stays private, and
    the run's synthetic outputs may be kept with it (S3 section 9):
    - **The run** (2026-12-02): `d6-run1-20261202T165058Z`, started
      at 22:39:29 PKT (UTC+5; its start line) on 2026-12-02, ended
      `done` at 00:23:12 PKT on 2026-12-03, after 1 h 43 min 43 s;
      the launcher and the wrapper exited 0. Context 17,408 tokens, KV
      cache q8_0, gold v1.0, the prompts frozen in `a67178a`, and the
      three candidates Qwen3-4B, Qwen3.5-4B and Qwen3-8B.
    - **The report** (2026-12-06): exit 0, report complete. No
      candidate passes every gate: all three fail gates M, A and S;
      Qwen3-4B and Qwen3-8B also fail T, and Qwen3.5-4B fails C; J
      and L pass for all three. Under rule 5 (section 8 of
      [D6-CRITERIA-NOTE-S3.md](D6-CRITERIA-NOTE-S3.md)) nothing is
      pinned and there is no winner. `report-1.json` has the SHA-256
      `c61f069390068ba98adb429a6cadc5a13802993c0b3ef06e044719b1083afb92`.
    - **Rule 5 decided** (2026-12-06): the project owner, as senior
      sponsor, chose option (b), to revisit D6 by a new signed
      decision, not option (a), to amend the run conditions and
      re-run, because gates A and S fail for all three on model or
      prompt output, outside the five items option (a) may amend. No
      runtime pin. Any later run first stops the WSL VM swapping,
      which failed gate M's swap check for all three
      ([DECISIONS #57](DECISIONS.md#57-first-d6-bake-off-run-nothing-pinned-d6-to-be-revisited)).
  - **H5b: AMB-29 ruled and the gold freeze** (2026-12-01 to
    2026-12-02), on `sprint7/phase1-harness` after its fast-forward to
    `626dca4`, the merge commit of pull request #21, which merged the
    docs that record pull request #20 (`1b62449`) into `main` on
    2026-12-01 after its three CI checks passed. The two commits below
    and their docs (`f4d9758`) were merged by pull request #22
    (`3605f7a`) on 2026-12-02, after its three CI checks passed:
    - **The real requests counted** (2026-12-01): on the committed
      frozen inputs and gold v1.0, on all three candidates' servers in
      the loopback-only namespace, at a context of 21,504 tokens with
      the q8_0 KV cache. Every request fits; the largest use is 14,141
      tokens, a cap-session repair bound on Qwen3.5-4B's tokenizer
      (14,115 on Qwen3-4B and Qwen3-8B).
    - **AMB-29 ruled** (2026-12-01): the run's context for all three
      candidates is 17,408 tokens, the largest use divided by 0.9, plus
      1,024 tokens of headroom, rounded up to a multiple of 1,024. The
      q8_0 KV cache of [D6-CRITERIA-NOTE-S3.md](D6-CRITERIA-NOTE-S3.md)
      stood at that context, and no new signed note was needed then.
      The memory check at that context, an estimate from the dry run,
      left about 540 MiB under gate M's budget of 4,489 MiB; the run
      night measured it. AMB-133, an approved reading deferred with the
      audio-measurement code the harness does not have, stays without
      an open-rulings entry or a marker (the project owner,
      2026-12-02).
    - **Checked at 17,408** (2026-12-02): counted again,
      every request fits (limit 15,667), with the same uses. The
      start-up logs with q8_0: all three candidates start, with every
      layer on the GPU (37 of 37, 34 of 34 and 37 of 37), a context per
      slot of 17,408 and 2 graph splits each; the KV cache is 1,300.5
      MiB for the two Qwen3 models and 289 MiB for Qwen3.5-4B; the
      launch command line and environment are as frozen. Qwen3-8B still
      fails gate M and is still run, as S3 expects. Neither the runs nor
      the ruling are in the repository, so they cannot be checked from
      git.
    - `b261ed4` — **AMB-29 closed in the harness:** `report.OPEN_RULINGS`
      is now empty, so a report's `open_rulings` list is `[]`; the
      NEEDS-OWNER(AMB-29) marker in `client.py` becomes a plain AMB-29
      comment with the same text; `test_hygiene.py` lists no open marker
      and counts AMB-29 as ruled, and `test_report.py` expects
      `open_rulings` empty. No other behaviour change, and no
      NEEDS-OWNER marker remains in the harness. 6184 passed, 3
      skipped; `ruff check` and `ruff format --check` on
      `app/evaluation` are clean, and `mypy --python-version 3.10` finds
      no issues in the 22 source files of `app/evaluation/bakeoff` and
      the 4 of `app/evaluation/demo`.
    - `e8b76ca` — **the freeze on gold v1.0:** `app/evaluation/frozen/`
      gains `cap-sessions.json` (the four cap sessions `cap_1` to
      `cap_4`, each the ids of the conversations it joins, in join
      order, and each reaching 20 in-scope checkable gold rows) and
      `EXPECTED-FREEZE.json` (the gold version, the gold manifest and
      every freeze hash), and its README now covers them. The command
      line's `freeze gold` built both from the committed gold v1.0 and
      frozen inputs, through the wrapper (88 requests; the overlap and
      delimiter counts all 0). Copied into `app/evaluation/frozen/`,
      they passed `freeze gold --check-only` byte for byte, and the
      project owner spot-checked and approved both. Data and the frozen
      README only, with no Python: 6184 passed, 3 skipped.
  - **Gold set v1.0** (2026-12-01), on `sprint7/phase1-harness` after
    its fast-forward to `f7bc409`; merged with its docs (`408c2ea`) by
    pull request #20 (`29775cd`):
    - `6f6e3ad` — **the gold set frozen as v1.0**: 63 synthetic
      conversations and 200 items (`gs_0001` to `gs_0200`) in
      `app/evaluation/gold/v1.0/`, with `MANIFEST.sha256` over the
      three data files (each hash over the file's LF bytes); v0.1 to
      v0.4 unchanged. No item changed from v0.4, and every item stays
      as re-checked under guide v0.7. The project owner re-labelled a
      stratified blind sample of 40 items on 2026-12-01, drawn on
      2026-10-25 (guide section 13): `checkability` agreed on all 40,
      kappa 1.0 (bootstrap 95% interval 1.0 to 1.0), at or above the
      0.6 bar of [D6-CRITERIA-NOTE-S2.md](D6-CRITERIA-NOTE-S2.md)
      section 11 item 1; `domain` gave kappa 0.70 and `time_sensitive`
      0.75, and no label was corrected. The figures describe the
      sample, not the whole set (the gold README gives the rest). G31
      rests on v0.4's check, since no G31 input changed; the build's
      other checks passed, among them every minimum in guide section
      12. The project owner ran the build on the host. The manifest
      matched the bytes in git (3 of 3). With `app/evaluation/gold/v1.0/`
      present at `f7bc409`, before the commit: 6184 passed, 3 skipped
      (.venv; no WSL run); main suite 1797 passed; ruff and ruff format
      clean; mypy clean on the 22 harness and the 4 demo source files;
      no test reads the committed gold files. Data and the gold README
      only; no code or test changes.
    - **Accepted** (2026-12-01): the project owner confirmed that gold
      v1.0 meets the first item in *Acceptance evidence* (the gold set
      frozen and versioned, with its intra-rater agreement reported),
      which completes Phase 1's first plan bullet (1 of 6; see *How the
      percentage is computed*). The gold README records one caveat: the
      agreement with the AI drafts, and the share of rows the owner fixed
      from those drafts, were not computed. Plan v1.1 does not ask for
      them. Pull request #20 (`29775cd`) merged `6f6e3ad` and its docs
      into `main` on 2026-12-01, after its three CI checks passed. The
      confirmation cannot be checked from git.
  - **H5a's frozen inputs** (2026-11-28), on `sprint7/phase1-harness`;
    merged with its docs (`ecd20ab`) by pull request #16 (`0138099`):
    - `a67178a` — **H5a's frozen inputs, their hash file and the
      synthetic dev set**, the data commit of H5a after its code
      (`feee39a`). `app/evaluation/frozen/` holds five prompt files under
      `prompts/` (the extraction prompt set, the reasoning-probe prompt
      and the retry wording), `probe.json` (the reasoning probe: 20
      claims, each with 5 sources), `warmup.json` (the discarded warm-up
      conversation), the hash file `INPUTS.sha256` over those seven files
      (each hash over the file's bytes with LF line ends; the loader
      checks it before it parses any file) and a README that is not
      hashed (since `e8b76ca` the folder also holds the two gold freeze
      files; see *H5b* above). `app/evaluation/devset/` holds the
      synthetic dev set the extraction prompt and the retry wording were
      developed on, with one candidate, Qwen3-4B: 12 files and a README,
      not hashed and read by
      no module or test; its labels are the drafter's, not approved by
      the project owner. Everything is synthetic and written fresh, with
      no gold text and no verdict labels. The project owner reviewed and
      approved the prompts, the retry wording, the probe and the warm-up
      before the freeze, and the dev set is committed on the project
      owner's go. The SHA-256 of `INPUTS.sha256` as stored in git is
      `24ab0d354a42c2bc9d2c9a9a566ba31d05108100117f458cf290bce1da36ee1a`.
      Data files and a two-line `.gitattributes` rule that keeps LF line
      ends in the two folders; no code or test changes. The hygiene test
      that verifies the committed inputs against their hash file, skipped
      until this commit, now runs: 6184 passed, 3 skipped.

    Harness tests at `a67178a` (2026-11-28, local `.venv`, CPython
    3.12.10): 6184 passed, 3 skipped (two need a symlink, which this host
    refuses, and one a directory name ending in a space, which this host
    drops); one more than the 6183 at `1f6d793`, from the hygiene test
    that the committed frozen inputs switch on. On WSL, Python 3.11.17,
    the same tests give 6180 passed and 7 skipped (all seven are f-string
    forms that only the Python 3.12 parser accepts, in `test_hygiene.py`).
    `ruff check` and `ruff format --check` on `app/evaluation` are clean
    (67 files), so are `ruff check .` and `ruff format --check .` (275
    files), and `mypy --python-version 3.10` finds no issues in the 22
    source files of `app/evaluation/bakeoff` and the 4 of
    `app/evaluation/demo`. No test uses a gold row, and H5a adds no
    NEEDS-OWNER marker. H5a changes no file outside `app/evaluation/`
    except the two `.gitattributes` lines. The main suite
    (`app/insights/tests/` and `app/agent_brain/tests/`) gives 1797
    passed locally at `a67178a`.

    **H5a complete** (2026-11-28): with `feee39a` and `a67178a` both on
    `main`, every entry of H5a's acceptance list holds (see *Acceptance
    evidence*). A security review of the range before pull request #16
    found nothing, and the pull request's three CI checks passed.
  - **Fact-check demo, not pinned** (2026-11-27), on `sprint7/demo`, cut
    from `sprint7/phase1-harness` at `ef8b556`; merged with its docs
    (`913c714`) by pull request #14 (`bec15ec`):
    - `1f6d793` — evaluation tooling in `app/evaluation/demo/`, outside
      CI's pytest and mypy paths like the harness. It shows claims, then
      verdicts that cite synthetic fixture sources, on three synthetic
      transcripts with nine fictional source bundles: one extraction call
      per transcript, with at most one repair, then one reasoning-probe
      call, with its bundle's sources, per claim that a bundle anchors; a
      claim on an out-of-scope segment is marked leaked and one that no
      bundle anchors has no evidence fixture, and neither sends anything.
      The model is Qwen/Qwen3-4B, shown as "not pinned"; every page
      carries a banner
      (synthetic data, fictional sources, verdict quality not measured,
      no D6 standing, not advice) and the label "no bake-off, no pin".
      It reuses the harness's `client`, `extraction`, `probe`, `inputs`,
      `frozen`, `launch` and `records` modules; the prompts load through
      the H5a loader, which checks `INPUTS.sha256` first. It writes one
      self-contained HTML page and one JSON record, created new outside
      OneDrive and `/mnt`. 165 new tests (pipeline, page, command line
      and hygiene, with a byte-identical golden page and record; sockets
      and process starts refused). `app/evaluation/tests` gives 6183
      passed and 4 skipped: the 6013 at `ef8b556`, the 165, and 5 new
      cases of the existing check that no test file names a gold path,
      one per new Python file in `app/evaluation/tests`. mypy
      (`--python-version 3.10`) and ruff are clean on
      `app/evaluation/demo`. The commit changes nothing outside
      `app/evaluation/`, so the main test lane is unchanged.
    - **First live page** (2026-11-27), rendered on the project's local
      machine inside the loopback-only namespace: Qwen3-4B (Q4_K_M) at a
      context of 21,504 tokens with the q8_0 KV cache of the signed note
      S3. It used the reviewed draft prompts; the frozen inputs were
      committed later, in `a67178a` (see *H5a's frozen inputs* above).
      Result: 21 claims; 14 verdicts (7
      SUPPORTED, 6 CONTRADICTED, 1 INSUFFICIENT_EVIDENCE), 6 claims with
      no evidence fixture and 1 leaked out-of-scope claim; every call was
      valid at its first attempt. Verdict quality is not measured; an
      informal read found one verdict at odds with its source and some
      checkable statements not extracted. The page is not in the
      repository, so these figures cannot be checked from git.
    - **Accepted** (2026-11-28): the project owner accepted the demo
      after reviewing its first live page. Before that, a count the
      project owner ran on the host found no demo text equal to a gold
      v0.4 text and none inside or containing one (all three counts 0).
      With the acceptance, the plan's fallback deliverable for
      2026-11-30 is met (see *Next milestone*). Neither the count nor the
      acceptance can be checked from git.
  - **Harness work after H4b** (2026-11-15 to 2026-11-22), on
    `sprint7/phase1-harness`; merged by pull request #14 (`bec15ec`),
    from `sprint7/demo`:
    - `feee39a` — **H5a's code:** the frozen-input loader (`frozen`: the
      file formats and the hash file `INPUTS.sha256`, checked before any
      parse), the run command line (`cli`: `freeze inputs`, `freeze
      gold`, `run` and `context`; `report` and `void` go to `entry`
      unchanged) and the wrapper (`wrapper`: every step that reads gold
      runs with its output in a log on the host, and the console shows
      only `key: value` fields whose values match a fixed grammar: exit
      codes, ids, counts, hashes, fractions, fault kinds, and values from
      fixed sets or fixed patterns (such as the command name, the
      decision rule, the error class, the gold version and report file
      names), with the log's file name and a count of anything
      withheld). 5876 passed, 4 skipped (the new skip waited for the
      committed frozen inputs). Its frozen inputs followed in `a67178a`.
    - `b69e580` — **claim fidelity and per-proposition recall**, the two
      reported-only metrics of note section 5.2, as the project owner
      ruled them (AMB-4), in the new module `fidelity`. 6024 passed, 4
      skipped.
    - `903124d` — the NEEDS-OWNER markers of the readings the project
      owner ruled on 2026-11-21 become plain comments; only AMB-29 stayed
      open (ruled on 2026-12-01 and closed in `b261ed4`). No behaviour
      change. 6011 passed, 4 skipped.
    - `0ed28b3` — [D6-CRITERIA-NOTE-S3.md](D6-CRITERIA-NOTE-S3.md), signed
      2026-11-22: the q8_0 KV cache and the claim-fidelity definitions
      ([DECISIONS #56](DECISIONS.md#56-d6-criteria-note-s3-kv-cache-type-and-claim-fidelity-definitions);
      [register](FACTCHECK-AGENT-PHASE-0.md#1-decision-register), row D6).
      Docs only.
    - `ef8b556` — the command line's context check counts each frozen
      request in both forms, constrained and unconstrained, as the
      runner's pre-run check does (a first part of H5b). 6013 passed, 4
      skipped.

    The counts are those in each commit message (`.venv`, CPython 3.12).
    The harness's test evidence at `a67178a` is under *H5a's frozen
    inputs* above.
  - **Gold set v0.1 to v0.4** (2026-10-23 to 2026-10-25), on
    `sprint7/phase1-gold-set`, merged by pull request #4 (`c021e03`):
    [GOLD-SET-LABELLING-GUIDE.md](GOLD-SET-LABELLING-GUIDE.md), now v0.7
    with rulings G1–G45, and the set in `app/evaluation/gold/`, then v0.4
    (frozen as v1.0 in `6f6e3ad`; see above): 63 synthetic conversations
    and 200 items, meeting every target and
    minimum in guide section 12 (`ab14378`, `1652a57`, `50a7d25`,
    `d7071b2`). An AI assistant drafted every item and the project owner
    checked each one. Data preparation; no code.
  - **D5 run deadline and D6 criteria note** (2026-10-28, 2026-10-30), on
    `sprint7/phase1-d5-deadline`, merged by pull request #5 (`3a22ed2`):
    [D6-CRITERIA-NOTE-S1.md](D6-CRITERIA-NOTE-S1.md) (`420f659`) and
    [D6-CRITERIA-NOTE-S2.md](D6-CRITERIA-NOTE-S2.md) (`ed6792c`);
    [DECISIONS #54–#55](DECISIONS.md#phase-1-bake-off-inputs-2026-10-28).
  - **Bake-off model-weight record** (2026-10-30), on
    `sprint7/phase1-bakeoff-weights`, merged by pull request #6
    (`a16f72c`): [DATA-FLOW.md](DATA-FLOW.md) §4 (`be42d0d`).
  - **Bake-off harness H1 to H4b** (2026-11-04 to 2026-11-14), on
    `sprint7/phase1-harness`; H1 to H3 merged by pull request #8
    (`6534094`), H4a (`ad6b79e`) by pull request #10 (`0bd99d0`), and
    H4b (`7f91130`) by pull request #12 (`efb1f03`):
    evaluation tooling in `app/evaluation/bakeoff/`, outside CI's pytest
    and mypy paths and linted by CI's ruff (S2 section 11 item 9).
    - `fb4a5d8` — **H1, the scoring core:** gold-set loading with the
      manifest check, strict parsing of one extraction response, the
      section 5 matching and metrics, gates A and S on exact fractions,
      and the section 8 paired bootstrap. 548 tests.
    - `91d8289` — **H2, the model-server client:** constrained schemas
      with pinned hashes, probe parsing, and a client limited to
      `http://127.0.0.1:<port>`, with the retry, the timeouts, the
      context check and frozen call records. 1561 new passing tests and
      11 strict xfails.
    - `cf874ee` — **H3, the runner and its records:** frozen requests
      built only from gold v1.0, the frozen launch line and start-up
      checks, an append-only run directory outside OneDrive, and the
      runner (pre-run checks, three interleaved runs, faults and voids).
      1329 new passing tests; H2's 11 strict xfails now pass. Before the
      commit, one local end-to-end pass on synthetic inputs, in a
      loopback-only network namespace, drove the pinned server through
      the runner.
    - `ad6b79e` — **H4a, the gates, decision and report:** scoring a
      stored run directory and writing its report; merged by pull request
      #10. New modules: `evidence` (the machine-evidence values gate
      M reads, with no file access), `gates` (the integrity checks on
      the stored records, the schedule end, the units to mark, and gates
      L, J, C, T and M beside H1's A and S, plus the reported-only
      blocks), `decision` (the section 8 case-1 margin on the literal
      reading with the section 3.13 three-run variant, pin rules 1 to 5
      with each step recorded, and the `FACTCHECK_LLM_MODEL` and
      `FACTCHECK_LLM_REVISION` values of a pin), `report` (the body of
      `report-<n>.json`, the report of record, as one ASCII JSON line
      with exact fractions; a fixed Markdown placeholder until H5c renders
      the Markdown; the section 9 caveats; and a walk that refuses any
      configured path or home-directory form) and `entry` (the report
      and void commands as the Python function `entry.main(argv)`; no
      command-line wiring yet: no `__main__` and no console script).
      Hooks in `records.py` and `launch.py`; `runner.py` changes a
      docstring only. 983 new passing tests. At this commit it loaded
      no machine evidence, so gate M could not pass and a scored report
      pinned nothing (rule 5), and a run to be scored that held an
      attempt's host record was refused; H4b (`7f91130`) ends both. When
      it was committed, no model or server had run through this code.
    - `a97679c` — **the harness messages cite the signed note:** twelve
      operator messages of the report and void commands, and one note in
      every scored report body, cited rule ids of a milestone spec outside
      the repository. Eleven now cite sections of the signed D6 criteria
      note and two drop the citation. Only string text changes in
      `gates.py`, `report.py` and `entry.py`. A hygiene test keeps such ids
      out of the strings the harness uses at run time. 24 new passing
      tests.
    - `7f91130` — **H4b, the machine sampler and the schedule entry
      point:** the machine evidence that gate M reads, measured around
      each timed and contended attempt, and the function that runs a
      schedule with those hooks; merged by pull request #12. New module
      `machine`: before each attempt, the compute-apps check for any other
      CUDA process, the swap counter and the GPU sampler (`nvidia-smi` at
      20 samples a second, with a floor of 10); during it, a `/proc`
      thread that reads the server's RssAnon; after it, `proc.csv` and
      `host.json` beside the server log; the contention hooks, which
      discard the command's output and keep only a hash of its argv; and
      `load_evidence`, which reads the logs back. `entry` gains
      `EntryConfig`, `ScheduleOutcome`, `load_entry_config` (the
      operator's private config, refused before any directory exists if
      a run-condition check is not exactly "passed" or an operator value
      does not parse), `load_machine_config` (the config's machine
      settings alone), `build_deps` and `run_bakeoff` (runs one schedule
      and never scores; until H5 a schedule starts only from Python).
      The report command now loads the machine evidence, so gate M is
      measured, and H4a's refusal of a run that holds an attempt's host
      record is gone. 421 new passing tests. A known limit: in a window
      of microseconds, a contention command that ended early can be
      recorded as terminated, so the report lists the together session
      as present, not partial; gate M's swap and RAM figures are not
      affected. When it was committed, no model, server or `nvidia-smi`
      had run through this code; the `nvidia-smi` command lines, line
      form and compute-apps header follow an operator capture in WSL,
      inside the loopback-only namespace.

    Harness tests at `efb1f03` (2026-11-14, local `.venv`, CPython
    3.12.10): 4877 passed, 3 skipped (two need a symlink, which this host
    refuses, and one a directory name ending in a space, which this host
    drops); 421 more than the 4456 at `0bd99d0`. On WSL, Python 3.11.17,
    the same tests give 4873 passed and 7 skipped (all seven are f-string
    forms that only the Python 3.12 parser accepts, in `test_hygiene.py`).
    The tree under `app/` is the same as at `7f91130`, where, with every
    outbound socket refused, the same tests pass and make no socket call.
    `ruff check` and `ruff format --check` on `app/evaluation` are clean
    (48 files), `ruff check .` is clean, and `mypy --python-version
    3.10 app/evaluation/bakeoff` finds no issues in 18 source files. CI
    runs neither these tests nor this mypy, so these local runs are
    the harness's only test evidence. No test uses a gold row, and
    the harness held no prompt text at that commit (the frozen prompt
    files came in `a67178a`, in `app/evaluation/frozen/`). Readings the
    note does not settle were marked NEEDS-OWNER in the code at `efb1f03`
    (`b69e580` and `903124d` closed all but AMB-29, and `b261ed4` closed
    AMB-29, so none is now): AMB-1 to AMB-4,
    AMB-26 to AMB-30, AMB-66 and AMB-69; H4a's AMB-106, AMB-116, AMB-129,
    AMB-130, AMB-134, AMB-135, AMB-136, AMB-137 and AMB-139; and H4b's
    AMB-108 and AMB-140, with a second AMB-69 site in `run_bakeoff`. H1
    to H4b change no file outside `app/evaluation/`, and the main suite
    (`app/insights/tests/` and `app/agent_brain/tests/`) still gives
    1797 passed locally at `7f91130`.
- **Phase 0 complete (2026-10-19).** The project owner (sole maintainer),
  who holds every role in the register, signed the remaining register
  decisions, added D3b, D10-T and U1–U10 to the register with their own
  phase dates, approved §2, §3 and §6 with their amendments (§5 and §7 with
  §3), confirmed the per-phase gate reading and the `ClaimSpan` freeze-list
  change, and recorded the gate dates: Phase 0 opened 2026-09-04. See
  [PHASE-0 §1](FACTCHECK-AGENT-PHASE-0.md#1-decision-register) and §8, and
  [DECISIONS #50–#52](DECISIONS.md#phase-0-sign-off-2026-10-19). D1, D2 and
  D10 were signed earlier (`2a539d3`, `dacc926`).
- **Phase 0 policies written** (`c6284b6`) and approved on 2026-10-19: §2 API
  contract, §3 compatibility, §5 verdict mapping, §6 privacy and source
  policy and §7 configuration; §4 persistence is binding through D1.
- **D3 gold-set scoping brief** written — [`D3-GOLD-SET-BRIEF.md`](D3-GOLD-SET-BRIEF.md)
  (`8fd3972`). A recommendation, not a decision.
- **Prerequisites landed early** (not counted as phase deliverables):
  - `1cd5350` — the v1 verdict map has no default; an unmapped verdict
    raises. Pinned by `test_verdict_map_is_total`.
  - `ff84664` — `app/insights/tests/test_db_schema_evolution.py` pins what
    `create_all()` can and cannot change — the behaviour the new-tables-only
    rule relies on.
  - `c1b35d9`, `cedfe96` — **M1: outbound request URLs kept out of the
    logs.** `setup_logging()` pins the `httpx` and `httpcore` loggers to
    WARNING, so API keys and claim subjects in source-client URLs no longer
    reach INFO logs; a failed Java callback logs the error class and HTTP
    status instead of httpx's error text (which embeds the callback URL).
    Pinned by `app/insights/tests/test_logging_hygiene.py` (17 tests:
    success, 4xx, 5xx-then-retry and transport-error paths; failed callback;
    Docker entrypoint import; unchanged `POST /v1/fact-check` response).
    Light suite 809 passed, 1 skipped.
  - `9aff207` — **M2: bad provider replies never become verdicts or 500s.**
    Non-finite numbers, non-object or undecodable JSON, wrong nested types,
    over-large or degenerate values and over-deep metadata from any source
    client end as the existing `SOURCE_UNAVAILABLE` for that claim only; the
    engine isolates each claim, `POST /v1/fact-check` stays 200 with strict
    JSON, and `/v1/process-audio` stays 200 with `fact_checks_v2` degraded per
    claim. No v1 model change. Pinned by
    `app/insights/tests/test_factcheck_source_replies.py` (223 tests). Light
    suite 1032 passed, 1 skipped.
  - `dc03a44` — **M3: `exchangerate.host` failures are named, not silent.** The provider
    requires an access key on every call (owner-verified 2026-10-11: keyless
    `/latest` returns `success: false`, error 101 `missing_access_key`), and no
    key is configured, so every `CURRENCY_RATE` claim is `SOURCE_UNAVAILABLE`.
    The result now says why ("provider requires an access key") and the log
    carries the provider's error code and type only. Provider unchanged. 11 new
    tests in the same module. Light suite 1043 passed, 1 skipped.
  - `8e51a94` — **M4: over-long numbers in the transcript never 500 either
    endpoint.** The detector drops a claim whose number has more than 15
    digits (a float's guaranteed decimal precision; real prices, rates and
    temperatures need far fewer), so no claimed value can become infinite;
    `POST /v1/fact-check` answers 200 with that claim dropped. As a second
    layer, `/v1/process-audio` checks the fact-check payload as strict JSON
    before saving or returning it and falls back to the failed stub, so it
    cannot 500 because of fact-check. 35 new tests. Light suite 1078 passed,
    1 skipped.
  - `1dbfac7` — **M5: the claim detector stops reading names and counts as
    prices.** A crypto, stock or commodity number followed by what it counts
    or measures, or by another currency ("Ada is 30 years old", "Meta is 30
    people", "5 per cent", "50 a month", "95000 rupees") is no longer a price
    claim. A subject that is also a name or an everyday word ("Ada", "Sol",
    "Brent"), or a stock ticker ("Meta"), needs price context ("$",
    "dollars", "a barrel", or a price verb) unless written in capitals. "1 USD = 280 PKR"
    is read as a rate (amounts of 1, 10, 100, ...), and "95k", "24 hundred"
    and "1.2 million" scale the value. Every detector pattern now scans in
    linear time. No v1 model change. 423 new tests, red-checked against the
    previous detector (352 of 433 fail there); two adversarial review
    rounds. Light suite 1501 passed, 1 skipped. Remaining limits:
    [FEATURES.md §4.3](FEATURES.md#43-known-functional-limits-of-the-detector).
  - `dc9caf3` — **M6: text outside Latin-1 no longer fails the PDF.** Common
    punctuation maps to its nearest Latin-1 form (curly quotes, dashes,
    ellipsis, the euro sign as "EUR") and any other character prints as "?",
    so the report is produced and `PDF_FAILED` no longer fires for it; the
    JSON response keeps the original text. 6 new tests, red-checked first
    (`UnicodeEncodeError`, `PDF_FAILED`). M6 is containment only (owner,
    2026-10-17): a Unicode-capable PDF font is still required before
    Phase 6, for readable Urdu and Arabic.
  - `a712146` — **Stored rows with non-finite numbers read back as null**
    (the approved old-rows fix). Re-checking showed the route already
    rendered them as null through its serializer; the repository now returns
    None for every non-finite number itself. 2 new tests.
  - **Security and reliability hardening** (2026-10-16 to 2026-10-17), from a
    review whose detailed list is tracked privately; fixed in small commits,
    each code fix with its own regression tests:
    - `ff874de` — API key and declared size are checked before a request
      body is read; the bytes that arrive are counted.
    - `2bb6593` — `/v1/process-audio` runs the pipeline in a worker thread,
      one run at a time per worker (the event-loop part of the process-audio concurrency prerequisite).
    - `1d967c5` — the fact-check evidence cache is safe across threads.
    - `93dda14` — insight routes and models accept only finite numbers.
    - `702d23d`, `395f6ff` — rate-limit buckets use only accepted keys; the
      staging recipe sets a key.
    - `8103360` — Agent Brain keeps one review per fact-check claim
      (the Agent Brain dedup prerequisite).
    - `0011dd7` — fixed public error messages; logs carry the exception class.
    - `83803b5` — provider replies are read up to 1 MiB; a failed subject is
      fetched once per run.
    - `718d763`, `5696e32`, `98a319a`, `3bf7506`, `c661bad` — SQLite
      directory path, partial ffmpeg output removed, faster title
      comparison, accurate purge count, CI checks the gitleaks checksum.

    Light suite 1579 passed, 1 skipped.
  - **Owner decisions implemented** (2026-10-17), one small commit each,
    under the size rule; records in
    [DECISIONS #33–#49](DECISIONS.md#security-and-reliability-decisions-2026-10-17):
    - `dc97a84` — a failed topic step returns a fixed message.
    - `d7f9075` — staging fails closed without keys; compose binds to
      loopback.
    - `948c49d` — `/v1/process-audio`: one run and two waiting uploads per
      worker by default, then 503 with `Retry-After: 30` (completes the
      process-audio concurrency prerequisite).
    - `6c17c72` — audio longer than two hours gets 413 `AUDIO_TOO_LONG`,
      checked with ffprobe before decoding and an ffmpeg hard stop; never
      truncated.
    - `e802fcd` — insight writes 60/minute and reads 120/minute per caller;
      the session list takes `limit` (default 100, at most 500) and
      `offset`.
    - `da92ae4` — a fact-check run checks at most 25 claims and starts no new check after 20 s;
      the rest are counted as skipped.
    - `cbdafb4` — insight and fact-check records are deleted after 30 days,
      by the retention sweep, now at startup and hourly.
    - `f8bc3ed`, `c53c71d`, `0f9c4c1` — an error never overwrites a good
      stored record; an insight error fails its stage and skips the Agent
      Brain; a missing stage package fails only that stage.
    - `98730c3` — pipeline sentiment reaches the insight engines as
      positivity, so insight scores for processed audio change.
    - `2721a73`, `e25a3b2`, `660558c`, `fb56d7d` — mock diarization is
      flagged; the log level is applied and threshold profiles are marked
      not implemented; `/readyz`; compose CPU and memory limits and TLS at
      the ingress.
    - `45a5b22` — currency rates from open.er-api.com (the forex decision,
      option A), with DATA-FLOW.md and the PHASE-0 §6.4 source policy in
      the same commit.
    - Recorded without code: one trust group for API keys, to revisit
      before any direct customer access (DECISIONS #33); the
      authentication-before-422 order and the raw insight route's refusal
      of non-finite numbers were accepted.
    - The approved dependency scan ran once, read-only; its results are
      tracked privately and nothing was upgraded.
  - `dbae452` — **M7: keyword rules match whole words only.** The flag rules
    (hesitation, aggression, lie risk), the intent rules and the
    email-draft triggers match a keyword only where it is not part of a
    longer word, so "um" is no longer found in "number" or "send a" in
    "send all" (`app/utils/text_match.py`). The other Agent Brain agents
    keep substring matching; no vocabulary changed. 49 new tests,
    red-checked against the previous code (all 17 part-of-a-word cases
    fail there).

    Light suite 1730 passed, 1 skipped; `ruff check .` and mypy clean.
  - **Pull-request review fix round** (2026-10-19), approved by the owner
    after two independent reviews of the pull request; one commit per fix,
    each red-checked and reviewed:
    - `ee2e15b` — whole-word rules list the article, pronoun and inflected
      forms they would otherwise miss (email triggers such as "send an" and
      "share these"; "umm", "hates", "apologized" and others); the email
      title drops a leading article only as a whole word
      ([DECISIONS #32](DECISIONS.md#32-m7-keyword-rules-match-whole-words-only)).
    - `efdd1a9` — fact-check provider replies are requested uncompressed,
      and a reply in any other content encoding is refused before its body
      is read.
    - `8563572` — the test suite never reads `.env` and uses a temporary
      database and job folder.
    - A docs commit corrected claims that went further than the code:
      fact-check egress, when the process-audio 503 and 429 come, the
      fact-check deadline, the callback replay check and deployment
      requirements.

    Light suite 1781 passed, 1 skipped; ruff and mypy clean.
  - **Diarization fix** (2026-10-24), approved by the owner; on
    `sprint7/diarization-fix`, merged by pull request #3 (`4025199`):
    - `9887e0b` — diarization loads `pyannote/speaker-diarization-3.1`
      with PyTorch's weights-only loader on (six checkpoint classes
      allowed by name); `requirements.txt` declares matplotlib; a run
      whose pipeline never loaded carries `DIARIZATION_UNAVAILABLE`; the
      mock reads the duration from the file header
      ([DECISIONS #53](DECISIONS.md#53-diarization-uses-pyannote-31-under-the-weights-only-loader)).
      10 new tests, red-checked (6 of the first 7 failed on the previous
      code), plus a check on the real models.

    Suite 1794 passed locally; light stack 1790 passed, 2 skipped; ruff
    clean; mypy clean with `--no-site-packages`.
  - **Diarization without a Hugging Face login** (2026-10-24), a
    follow-up from the review of the diarization fix; on
    `sprint7/diarization-no-login`, merged by pull request #7 (`c86f0fc`):
    - `670b4de` — the diarization service no longer calls
      `huggingface_hub.login()` on each cold load; the token still goes
      to pyannote with the load. No login network call, no token written
      to disk, and with the models cached diarization now loads under
      `HF_HUB_OFFLINE=1` ([DATA-FLOW.md](DATA-FLOW.md) §3). 3 new tests,
      red-checked (2 failed on the previous code; the token control
      passed), plus an offline check on the real models.

    Suite 1797 passed locally; light stack 1793 passed, 2 skipped; ruff
    clean; mypy clean with `--no-site-packages`.
- **2026-10-11 audit and documentation sync** (on `sprint7/doc-sync`,
  merged by pull request #1, `49063bb`): stale
  operational docs corrected, PHASE-0 wording made consistent with its own
  register, this status document created.

## In progress

- **Phase 1, bake-off harness** — developed on `sprint7/phase1-harness`;
  all of it is on `main`: up to `ef8b556` since pull request #14
  (`bec15ec`), `a67178a` and its docs since pull request #16
  (`0138099`), and H5b's commits after `ef8b556`, `b261ed4` and
  `e8b76ca`, with their docs since pull request #22 (`3605f7a`). H1
  to H3 are done and merged by pull request #8 (`6534094`); H4a is
  done (`ad6b79e`)
  and merged by pull request #10 (`0bd99d0`); H4b is done (`7f91130`)
  and merged by pull request #12 (`efb1f03`; see *Completed*). H5a's
  code (`feee39a`), claim fidelity (`b69e580`) and a first part of H5b
  (`ef8b556`) are on `main`, merged by pull request #14 (`bec15ec`).
  H5a is complete: its frozen inputs, their hash file and the synthetic
  dev set (`a67178a`) were merged by pull request #16 (`0138099`; see
  *Completed*). H5b, the freeze on gold v1.0, is complete: gold v1.0
  (`6f6e3ad`) is on `main` since pull request #20 (`29775cd`); the real
  requests have been counted; AMB-29 was ruled on 2026-12-01 (a context
  of 17,408 tokens) and closed in `b261ed4`; the start-up logs at that
  context have been checked; and the cap sessions and expected freeze
  hashes were committed in `e8b76ca` (see *Completed*). The first real
  bake-off run ran on 2026-12-02; its report (2026-12-06) pins nothing
  under rule 5 (see *Completed* and *Next milestone*). A
  synthetic end-to-end pass with the real machine hooks, in the
  loopback-only namespace, is an operator step with its own approval; it
  had not run when `a67178a` was committed.
- **Prerequisite fixes** — only fixes that need no pending decision, one
  per milestone, smallest first. M1–M7, the old-rows fix, the decision-free
  hardening items, the owner-decided items and the pull-request review fix
  round are done. The items the owner parked are tracked privately.
- **Working rules** (project owner, 2026-10-16): the claim detector gets no
  new heuristics until Phase 3, only crash, security or performance fixes
  ([DECISIONS #26](DECISIONS.md#26-claim-detector-no-new-heuristics-until-phase-3));
  a milestone or security fix that grows past roughly twice its planned
  size, or needs a second rework round after review, stops for the owner
  ([DECISIONS #27](DECISIONS.md#27-size-rule-for-milestones-and-security-fixes)).

## Remaining

Ordered backlog. Phase numbers are the plan's.

1. **Open values** (see *Blockers*), each set before the phase that uses it.
2. **Prerequisite fixes**, smallest first (earliest phase each one gates
   in brackets):
   1. Java callback fires on every Agent Brain run — needs the D10 final-pass predicate and an exactly-one test; lands with Phase 6, which adds the re-run [6].
   2. Claim-detector limits left after M5 — past prices read as current ("I bought ETH at 1200"), capitalised acronyms read as tickers, any number after a coin, ticker or commodity read as a price ("Gold is 29.99 with free shipping"); listed in [FEATURES.md §4.3](FEATURES.md#43-known-functional-limits-of-the-detector). *Wait for Phase 3* (DECISIONS #26) [3].
   3. A Unicode-capable PDF font — M6 only contains the failure (DECISIONS #31) [6].
3. **Phase 1** — criteria note S4, which [DECISIONS #58](DECISIONS.md#58-d6-revisited-a-second-bake-off-run-under-a-new-criteria-note-s4) requires, signed by commit in the senior sponsor role before any held-out row reaches a model, with the inputs it fixes: the fresh sealed held-out set in place of gold v1.0 and prompts redeveloped on non-gold synthetic material only; if a scope step is used, the product role's ruling on it, with the legal role as well where signed D9 applies; before any later run, a stop to the WSL VM's swapping; H5c; the preconditions of the second run, which criteria note S4 fixes ([D6-CRITERIA-NOTE-S3.md](D6-CRITERIA-NOTE-S3.md) section 11 lists the first run's); the second bake-off run, with Qwen3-4B and Qwen3.5-4B only (Qwen3-8B dropped); a pinned model and runtime.
4. **Phase 2** — typed v2 models, OpenAI-compatible client, the `VOICEIQ_` settings named in PHASE-0 §7 (claim cap and run deadline renamed `FACTCHECK_AGENT_*`; no key reuses an existing name), stubbed boundary, the DB-polled runner's run model (U1). It may proceed with Phase 1 not complete ([DECISIONS #58](DECISIONS.md#58-d6-revisited-a-second-bake-off-run-under-a-new-criteria-note-s4)): under W1, D6 gates only the end of Phase 1, and U1, which is signed, gates Phase 2. U1's lease input stays unbound: Phase 2 builds the runner but binds no fixed lease length until a pin, or uses a lease that is renewed while the worker lives, as U1 allows.
5. **Phase 3** — claim extraction with segment/speaker/timestamp traceability, checkability gate, dedup, claim cap.
6. **Phase 4** — retrieval interface, trusted clients first, SearXNG adapter, `url_guard` SSRF controls, frozen fixtures.
7. **Phase 5** — evidence extraction, evidence-only verdicts, citation-ID validation, deterministic confidence, evidence cache.
8. **Phase 6** — job runner and `/v2/fact-check` routes, new tables, `fact_check_report`, v2 verdict map, D10 re-run (Agent Brain, then PDF) with exactly one callback, Unicode-safe cited PDF.
9. **Phase 7** — deadlines, concurrency bounds, circuit breaking, metrics, `DATA-FLOW.md` update, staged rollout.

## Decisions

Register: [`FACTCHECK-AGENT-PHASE-0.md` §1](FACTCHECK-AGENT-PHASE-0.md#1-decision-register).
Summary counts only: the **10** original register decisions are signed, and
**17** rows were added and signed on 2026-10-19 (D3b, D10-T, U1–U3, U4a–b,
U5a–c, U6, U7, U8a–c, U9, U10), so the register has 27 rows. Phase 0
exit deliverables: **3 / 3** approved. One project owner (sole maintainer)
holds every role ([DECISIONS #50](DECISIONS.md#50-one-owner-holds-every-phase-0-role)).

## Blockers

Real blockers only. None of the open values below blocked the start of
Phase 1 or the first bake-off run, which ran on 2026-12-02 (the one
ruling due before that run, AMB-29, was made on 2026-12-01). The second
run waits on criteria note S4, signed before any held-out row reaches a
model, with the inputs it fixes (the fresh sealed held-out set and the
prompts redeveloped on non-gold synthetic material only); if a scope
step is used, on the product role's ruling on it, with the legal role as
well where signed D9 applies; and on a stop to the WSL VM swapping
([DECISIONS #58](DECISIONS.md#58-d6-revisited-a-second-bake-off-run-under-a-new-criteria-note-s4);
see *Next milestone*). Each open value below is listed in
[PHASE-0 §8](FACTCHECK-AGENT-PHASE-0.md#8-exit-checklist) and must be set
before the phase that uses it:

- the Phase 2 runner and admission defaults that follow from D5's run
  deadline (set 2026-10-28) — Phase 2;
- the maximum evidence age per claim type, the remaining provider and
  Wikipedia terms, and the maximum excerpt length (PHASE-0 §6.3–§6.5) —
  Phases 4 and 5;
- whether `fact_check_report` shows `disabled` or `skipped` when the agent is
  enabled but its tables are missing (U7) — Phase 6;
- the `app.main` deployment recipe (U9) — before Phase 6 testing;
- whether `app.main` shares its `data/` volume with `app.insight_main` (U9)
  — phase not set (open);
- the Java action layer team's acknowledgement of PHASE-0 §3 — before the
  callback changes of Phase 6.

## Next milestone

**Phase 1 — model bake-off** (plan v1.1, Phase 1). The gold set is
frozen as v1.0 (`6f6e3ad`, on `main` since pull request #20, `29775cd`)
and the bake-off harness has
milestones H1 to H4b on `main`
(H4b merged by pull request #12, `efb1f03`; see *Completed*); H5a's
code, claim fidelity and a first part of H5b are on `main` too, merged
by pull request #14 (`bec15ec`). H5a's frozen inputs followed in
`a67178a`, merged by pull request #16 (`0138099`), so H5a is complete
and all of it is on `main` (see *Completed*). H5b is complete:
AMB-29 was ruled on 2026-12-01, the gold freeze was committed on
2026-12-02 (`b261ed4`, `e8b76ca`, on `main` since pull request #22,
`3605f7a`) and the first real run ran on 2026-12-02.
D5's run deadline was set and the D6 criteria note
([D6-CRITERIA-NOTE-S1.md](D6-CRITERIA-NOTE-S1.md): who may win, the gates,
the margin and the licence check) was signed on 2026-10-28; its launch line
was revised in S2 ([D6-CRITERIA-NOTE-S2.md](D6-CRITERIA-NOTE-S2.md)) on 2026-10-30,
and S3 ([D6-CRITERIA-NOTE-S3.md](D6-CRITERIA-NOTE-S3.md)) set the KV cache type
and the claim-fidelity definitions on 2026-11-22.

**The plan to the first run** (approved by the project owner on
2026-11-14; its fallback chosen on 2026-11-27). The plan aimed to give,
by 2026-11-30, the first bake-off run under the signed note; the note's
section 9 report, signed by the project owner; a provisional pin, or a
recorded no-pin; and a demo on synthetic transcripts that gives claims
and then verdicts citing fixture sources, with no retrieval or web
calls. Gold v1.0
was not frozen in time, so on 2026-11-27 the project owner chose the
plan's fallback: by 2026-11-30 the deliverable is the demo alone, on
Qwen3-4B, labelled "no bake-off, no pin" (`1f6d793`; see *Completed*).
The project owner accepted the demo on 2026-11-28, after reviewing its
first live page, so that deliverable is met; the demo is on `main`
(pull request #14, `bec15ec`).
The first bake-off run came after 2026-11-30: it ran on the night of
2026-12-02, and its report (2026-12-06) pins nothing under rule 5. On
2026-12-06 the project owner, as senior sponsor, chose rule 5's option
(b), to revisit D6 by a new signed decision, with no runtime pin
([DECISIONS #57](DECISIONS.md#57-first-d6-bake-off-run-nothing-pinned-d6-to-be-revisited)).
On 2026-12-07 the project owner, as senior sponsor, took that decision
([DECISIONS #58](DECISIONS.md#58-d6-revisited-a-second-bake-off-run-under-a-new-criteria-note-s4)):
nothing pinned now, and a second bake-off run with Qwen3-4B and
Qwen3.5-4B only (Qwen3-8B dropped), on prompts redeveloped on non-gold
synthetic material only, gated on a fresh sealed held-out set in place
of gold v1.0. The next step is criteria note S4, signed by commit in
the senior sponsor role before any held-out row reaches a model, with
the held-out set and the prompts it fixes and, if a scope step is used,
the product role's ruling on it, with the legal role as well where
signed D9 applies; then the second run. Any later run first stops the
WSL VM swapping (see *Completed*). The
fallback moves no plan bullet;
the percentage, now 6.94 %, moved only with gold v1.0 (see *How the
percentage is computed*). Phases 2 to 7 come after, though Phase 2
may proceed with Phase 1 not complete (see *Remaining*). H5 is split
in three:

- **H5a** (complete; `feee39a` and `a67178a`, merged by pull requests
  #14 and #16; see *Completed*): the
  frozen inputs that need no gold data, committed with a hash file, the
  frozen-input loader, the run command line and a wrapper that keeps gold
  data on the host. The project owner approved the prompts and the retry
  wording on 2026-11-21 and the reasoning probe on 2026-11-28; the inputs
  were frozen and committed on 2026-11-28, and pull request #16 merged
  them into `main` the same day.
- **H5b** (complete; gold v1.0, `6f6e3ad`, is on `main` since pull
  request #20, `29775cd`): the freeze on gold v1.0, with the
  cap-session list and the expected freeze hashes, and the context check
  on the real requests: the note gives every candidate 12,288 tokens and
  raises the context for every candidate if any request uses more than
  90% of it (note section 3.5). Since `ef8b556` the command line's check
  counts each request in both forms, as the runner's pre-run check does.
  Done: the count on the committed inputs and gold v1.0, on all three
  candidates' servers (largest use 14,141 tokens, a cap-session repair
  bound); the project owner's AMB-29 ruling of 2026-12-01, a context of
  17,408 tokens for all three, at which S3's q8_0 KV cache stood,
  closed in the harness in `b261ed4`; the count again at 17,408 (every
  request fits; limit 15,667); the start-up logs at 17,408 (all three
  start, every layer on the GPU); and the cap-session list and the
  expected freeze hashes, built by `freeze gold`, checked byte for byte
  and approved by the project owner (`e8b76ca`). The run's entry
  config and the pre-run checklist followed, and the first real run
  ran on the night of 2026-12-02 (see *Completed*).
- **H5c:** the Markdown report renderer. It is dropped first if time runs
  short; the JSON report is the report of record either way.

A schedule now also starts from the run command line: its `run` step,
which reads gold and so runs only through the wrapper, calls
`entry.run_bakeoff`. The `sampler-check` and `audio-vram` tools
for the note's section 11 item 7 memory measurements are not built
yet (they were planned for after 2026-11-30); until they are, the
operator takes those measurements.

Before the first bake-off run (2026-12-02), every precondition in the
note's section 11 had to hold, among them gold v1.0, frozen in
`6f6e3ad` after the
owner's blind 40-item re-label (kappa 1.0 on `checkability`, bar 0.6)
and on `main` since pull request #20 (`29775cd`),
the Annex A checks, the local model server of
record (U3: llama.cpp with model files pinned by revision and SHA-256;
its start-up logs at 17,408 tokens have been checked), the memory
measurement (an estimate from the dry run left about 540 MiB under
gate M's budget of 4,489 MiB; the first run measured it) and the
freeze hashes (built in `e8b76ca`). Of the readings marked NEEDS-OWNER
(see *Completed*), the project owner has ruled on every one: on AMB-4
on 2026-11-18 (implemented in `b69e580`); on the others, as implemented
or through the prompt review, on 2026-11-21 (`903124d`); and on AMB-29,
the repair size after a cut-off, on 2026-12-01, once H5b had measured
the real requests: the run's context is 17,408 tokens for all three
candidates (`b261ed4` closes its marker, so a report's `open_rulings`
list is empty). No NEEDS-OWNER marker remains in the harness, and no
ruling blocked the first run. The
model-weight downloads are recorded in
[DATA-FLOW.md](DATA-FLOW.md) §4 (`be42d0d`).

## Acceptance evidence

H5a's acceptance list (its plan, approved on 2026-11-15); each entry
holds at `a67178a` and still holds at `e8b76ca`, which differs from it
in docs files, `.dockerignore`, the gold set v1.0 data and the gold
README, the AMB-29 closure in `report.py`, `client.py` and two tests
(`b261ed4`), and the two gold freeze files and the frozen README
(`e8b76ca`; `INPUTS.sha256` does not cover them). At `e8b76ca` the
Windows harness run gave the same 6184 passed and 3 skipped, and ruff
and mypy were clean at `b261ed4`; WSL was not re-run. So H5a is
complete:

- the loader accepts a synthetic gold set shaped like v1.0 and refuses a
  tampered input file on a hash mismatch;
- the run command line runs a full synthetic schedule against a fake
  model server and a fake host;
- the wrapper tests show that no row-like text reaches the console,
  during a command or after it;
- the hygiene checks pass, among them one that fails if a test names a
  real gold version directory;
- the harness suite passes on Windows and on WSL, and ruff and mypy
  (`--python-version 3.10`) are clean;
- the size stays within the limits the project owner set on 2026-11-15,
  when asked under the size rule
  ([DECISIONS #27](DECISIONS.md#27-size-rule-for-milestones-and-security-fixes)):
  1,800 code and 6,000 test lines (the plan's figure was about 900 code
  and 2,000 test lines); H5a changes 1,662 code and 5,688 test lines, the
  count `git show --stat feee39a` gives for the `.py` files under
  `app/evaluation/bakeoff/` and `app/evaluation/tests/` (`a67178a`
  changes no `.py` file);
- the project owner has approved the probe and the prompt and retry
  wording, the committed hash file verifies, and the model used to develop
  the prompts is recorded (Qwen3-4B; `app/evaluation/devset/README.md`).

Phase 1 is complete when all of the following hold (plan v1.1, Phase 1 exit
deliverables); only the first holds so far:

- the Layer A+B gold set is frozen and versioned, with its intra-rater
  agreement reported (D3) — **met** (2026-12-01): gold v1.0 (`6f6e3ad`,
  on `main` since pull request #20, `29775cd`), which the project owner
  confirmed on 2026-12-01; the gold README reports the blind 40-item
  re-label (`checkability` kappa 1.0, bar 0.6). It does not report the
  agreement with the AI drafts or the share of rows the owner fixed from
  them, which were not computed. Plan v1.1 does not ask for them. This
  completes Phase 1's first implementation-work bullet (see *How the
  percentage is computed*);
- the bake-off has run on the gold set with the D6 criteria note signed
  first, and its report gives the measured baseline (extraction precision and
  recall, checkability F1, JSON validity, memory and latency on the D5
  machine). The first run (2026-12-02) ran on gold v1.0 with S3 signed
  first and pinned nothing
  ([DECISIONS #57](DECISIONS.md#57-first-d6-bake-off-run-nothing-pinned-d6-to-be-revisited)). Under
  [DECISIONS #58](DECISIONS.md#58-d6-revisited-a-second-bake-off-run-under-a-new-criteria-note-s4),
  the second run's report, with criteria note S4 signed first, gives
  that baseline on the fresh sealed held-out set that replaces
  gold v1.0, so this item stays open;
- a model and its serving runtime are pinned;
- the operating limits move from provisional to binding where Phase 1
  measured them, including D5's provisional run deadline;
- this document moves Phase 1 to *Completed*.
