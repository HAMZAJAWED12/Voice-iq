Last verified: 2026-12-14, 1e036fd
# Project Context

Background for people joining, reviewing or sponsoring VoiceIQ: what the
service is for, who is involved, how it got here, where it stands and what is
holding it up.

This doc is for humans. AI assistants working in the repo have their own
brief, [CLAUDE.md](../CLAUDE.md), which describes itself as the project brief
for any AI assistant (`CLAUDE.md` line 3). Where the two overlap, link to the
other rather than copying.

---

## What VoiceIQ is

| | |
|---|---|
| What this repo is | The Python audio-intelligence service of the wider VoiceIQ platform (`README.md` line 11). |
| What it does | Takes a call recording and returns a transcript with speakers, NLP (natural language processing) signals such as sentiment and topics, explainable insights, optional fact-checks, optional action recommendations and a PDF report (`README.md` lines 3-9). Automatic fact-checks and recommendations are both off by default (`app/insights/config/settings.py` lines 247-248 and 259-260). |
| How it runs | A FastAPI app with two entry points: `app/main.py` mounts the full pipeline, including `/v1/process-audio` (`app/main.py` line 64; `app/routes/process_audio.py` line 129); `app/insight_main.py` is the lightweight app, which serves the insight and Agent Brain routes but no audio route (`app/insight_main.py` lines 76-80). |
| Who acts on the results | A separate Java action layer (`README.md` line 11). No Java code lives in this repo (`git ls-files '*.java'` returns nothing). |

The Python service and the Java action layer meet in two places:

- **Pull.** The Java layer calls
  `POST /internal/v1/agent-brain/recommendations/generate` with its own
  context (`app/agent_brain/api/agent_routes.py` lines 25-26 and 38; the
  comment at `app/main.py` lines 66-68).
- **Push.** When the opt-in Agent Brain stage runs inside the pipeline
  (`VOICEIQ_AGENT_BRAIN_AUTO_RUN`, default off:
  `app/insights/config/settings.py` lines 259-260;
  `app/pipeline/orchestrator.py` line 758), the service sends signed
  recommendations to a Java callback (`app/pipeline/orchestrator.py` lines
  825-852; signing described in
  `app/agent_brain/integrations/java_callback_client.py` lines 1-14). The
  callback stays off unless both a callback URL and a shared
  secret are set (`app/agent_brain/config/settings.py` lines 16-17 and
  27-28).

For more detail, see [FEATURES.md](FEATURES.md) (what it does),
[ARCHITECTURE.md](ARCHITECTURE.md) and [SYSTEM.md](SYSTEM.md) (how it is
built), [EXPLANATION.md](EXPLANATION.md) (one call walked through for a
business reader) and [DATA-FLOW.md](DATA-FLOW.md) (every point where data
leaves the host).

---

## Who is involved

This section uses roles only. Each row says what the repo's own docs assign to
that role. Since 2026-10-19 one person, the project owner (sole maintainer),
holds every role the Phase 0 register names: senior sponsor, tech lead,
engineering manager, product, infrastructure and legal
([DECISIONS.md](DECISIONS.md) #50). The API consumers, the Java action layer
team and the N4b native-speaker reviewers are outside that.

| Role | Part in the project | Where the docs say so |
|---|---|---|
| Engineering (this repo's team) | Writes and maintains the Python service and the planning docs. | "Owner: engineering" headers in [FACT-CHECK-AGENT-STATUS.md](FACT-CHECK-AGENT-STATUS.md), [FACTCHECK-AGENT-PHASE-0.md](FACTCHECK-AGENT-PHASE-0.md), [TIER-N-PLAN.md](TIER-N-PLAN.md) |
| Project owner | Sets the working rules and makes the owner decisions outside the register, such as the currency-rate provider and the limits on the service (2026-10-17); holds every Phase 0 role, signed the Phase 0 decisions and owns register rows D3b, D10-T and U1–U10 (2026-10-19). | [DECISIONS.md](DECISIONS.md) (#26, #27, #33 to #56); register rows D3b, D10-T, U1–U10 |
| Senior sponsor | Decides register questions on open-source scope and on the model choice. | Register rows D4 and D6 |
| Tech lead | Decides the persistence and re-run questions and co-decides execution mode with product; confirmed the Phase 0 wording changes, together with the engineering manager (2026-10-19); decides several N4b questions. | Register rows D1, D2, D10; [PHASE-0 §1](FACTCHECK-AGENT-PHASE-0.md#1-decision-register) (W1) and §8 (W1–W3); [DECISIONS.md](DECISIONS.md) #51; [N4B-MULTILINGUAL-STRATEGY.md](N4B-MULTILINGUAL-STRATEGY.md) §7 (L2-L5) |
| Engineering manager | Decides who owns and resources the gold set; co-confirmed the Phase 0 wording changes (2026-10-19). | Register row D3; [D3-GOLD-SET-BRIEF.md](D3-GOLD-SET-BRIEF.md); [PHASE-0 §1](FACTCHECK-AGENT-PHASE-0.md#1-decision-register) (W1) and §8 (W1–W3); [DECISIONS.md](DECISIONS.md) #51 |
| Product | Decides first-release fact domains; co-decides execution mode (with the tech lead), how long v1 fields survive (with API consumers) and source-authority rules (with legal); decides who supplies and reviews the Urdu, Arabic and Roman-Urdu vocabulary. | Register rows D2, D7, D8, D9; N4b decision L1 |
| Infrastructure | Decides production hardware and the acceptable fact-check latency. | Register row D5 |
| Legal | Co-decides source-authority rules for high-stakes claims, with product. | Register row D9 |
| API consumers | Co-decide, with product, how long v1 and legacy `process-audio` fields must survive. | Register row D8 |
| Java action layer team | Runs the separate Java service; owns the Java side of the v2 callback signature. | [JAVA-CALLBACK-V2.md](JAVA-CALLBACK-V2.md) lines 3-4; [TIER-N-PLAN.md](TIER-N-PLAN.md) N1 |
| Native-speaker reviewers (N4b) | Supply and review the Urdu, Arabic and Roman-Urdu vocabulary. This is language work, not engineering work. | [N4B-MULTILINGUAL-STRATEGY.md](N4B-MULTILINGUAL-STRATEGY.md) §6 Phase 2 and §7 (L1) |

The register is [FACTCHECK-AGENT-PHASE-0.md §1](FACTCHECK-AGENT-PHASE-0.md#1-decision-register).
It is the only place decision status is kept; this doc does not repeat it.

---

## History

### Counts from git (at e4398b1)

| Measure | Value | Command |
|---|---|---|
| First commit | `f21300a`, 2026-02-10 | `git log --reverse` |
| Commits reachable from HEAD (`e4398b1`) | 215 (213 non-merge, 2 merges) | `git rev-list --count [--no-merges / --merges] e4398b1` |
| Merges | `032d822` (2026-04-25) and `49063bb` (pull request #1, 2026-10-19) | `git rev-list --merges e4398b1` |
| Commits on `main` | 214 (tip `49063bb`, 2026-10-19) | `git rev-list --count 49063bb` |
| Commits merged from `sprint7/doc-sync` by pull request #1 | 72 (16 on 2026-10-11, 16 on 2026-10-16, 33 on 2026-10-17, 3 on 2026-10-18, 4 on 2026-10-19) | `git rev-list --count 8fd3972..aa453f0` |

Commits per month (`git log --date=format:%Y-%m e4398b1`): Feb 6, Apr 4, May 19,
Jun 41, Jul 49, Sep 22, Oct 74. There are no commits in March or August 2026.

### Timeline

The work ran in **sprints** (the planned blocks of work, which the sprint table
in CLAUDE.md listed until `0ea4ddd`) and **tiers** (hardening, test-coverage, clean-up
and deferred-work passes run alongside and between the sprints). Date ranges
are commit dates; some ranges overlap.

| Dates | Work | Commits |
|---|---|---|
| 2026-02-10 to 02-12 | Repository created. The first audio pipeline is uploaded: the `process-audio` route, ASR (automatic speech recognition), diarization (who spoke when), alignment and NLP services, then the pipeline orchestrator and job file handling. | `f21300a`, `4c54e03`, `b4c5c86` |
| 2026-04-25 | Sprints 1-3 (the insight engines, the escalation and inconsistency engines, SQLite persistence) and the Sprint 4 handoff docs (`DOCS/00`-`10`) land in one commit. First CI (continuous integration) workflow. | `94f6479`, `032d822`, `37ee449` |
| 2026-05-03 to 05-05 | Sprint 5: rule-based fact-check engine. Pre-commit hooks. Docker hardening. | `592e8e7`, `fceeeac`, `6c12d9f` |
| 2026-05-20 to 05-23 | Tier 1: production-readiness security (API-key auth, payload caps, ffmpeg timeout, model-load locks). | `bb6e61b` to `7c9f4fc` |
| 2026-06-01 to 06-14 | Tier 2: unit and edge-case tests for six insight-core engines; CI lint and type checks added. | `0bd88b9` to `d78691e`, `1a9fbed` |
| 2026-06-14 to 06-21 | Tier 3, waves A, B and D: clean-ups, schema fixes, mypy made a required check. | `bc03d8e` to `b013e4a` |
| 2026-06-21 to 06-22 | Sprint 6: the Agent Brain, five rule-based recommendation agents plus the Java callback client. | `ef5b5e8` to `ef005dd` |
| 2026-06-21 to 09-19 | Tier 3, wave E: shared clamp helper, audio upload content check, orchestrator decomposition, alignment speed-up. | `e9cbd1f` to `d79ef0e` |
| 2026-07-25 | Tier S: eight security-hardening items, all committed the same day. | `58f81f2` to `ec8dc1e` |
| 2026-07-25 to 09-20 | Tier N: callback v2 spec (N1), lazy ML imports (N2), alignment tests and speed-up (N3), deadline phrases (N4a), language wiring for Urdu and Arabic (N4b-1 Phase 1), and the Agent Brain wired into the pipeline (L5). | `36697fd` to `17606d6` |
| 2026-09-04 to 10-19 | Sprint 7, Phase 0: contract and decision register, gold-set scoping brief, documentation sync, prerequisite fixes M1-M6, security and reliability fixes, the fixes the owner decided on 2026-10-17, the tech-debt milestone M7, the pull-request review fix round, the merge into `main` (pull request #1) and the Phase 0 sign-off. | `c6284b6`, `8fd3972`, `ace45e4` to `e4398b1` |
| 2026-10-20 to 11-14 | Sprint 7 after the Phase 0 sign-off: its merge into `main` (pull request #2); the diarization fix and the removal of its Hugging Face login (#3, #7); and Phase 1 so far: the gold set v0.1 to v0.4 with its labelling guide (#4), D5's run deadline and the signed D6 criteria note S1 and S2 (#5), the record of the bake-off model-weight downloads (#6), the scoring, model-server client and runner of the bake-off harness (#8) and the docs that record them (#9), the harness's gates, decision and report (#10) and the docs that record them (#11), and the harness's machine sampler and schedule entry point, with the docs that record them (#12). | `415dd88` to `efb1f03` |
| 2026-11-14 to 11-27 | The docs that record pull request #12 (#13); the plan to the first bake-off run; the harness's frozen-input loader, run command line and wrapper (H5a's code), its claim-fidelity metrics and a fix to its context check; the signed D6 criteria note S3; and a demo on synthetic transcripts, on a model that is not pinned. Pull request #14 (`bec15ec`) merged everything after pull request #13, including the docs that record the demo (`913c714`), into `main`. | `144fd66` to `bec15ec` |
| 2026-11-28 | The docs that record pull request #14 and the demo's acceptance, merged into `main` by pull request #15 (`d81e697`); and the frozen inputs of harness milestone H5a that need no gold data, with the hash file that pins them, and the synthetic dev set the prompts were developed on, merged into `main` with the docs that record them (`ecd20ab`) by pull request #16 (`0138099`); and the docs that record pull request #16 and H5a complete (`a292b07`), merged into `main` by pull request #17 (`9aabbff`); and the re-verified security doc and the docs that record pull request #17 (`85a0b12`), merged into `main` by pull request #18 (`e2ef1ba`); and a change that leaves the evaluation tooling and its data out of the Docker image (`fd6f127`), merged into `main` with the docs that record it (`76f3c0a`) by pull request #19 (`f7bc409`). | `4d2650d` to `f7bc409` |
| 2026-12-01 | The gold set frozen as v1.0 (200 synthetic items), after the project owner's blind re-label of 40 of them, merged into `main` with the docs that record it and pull request #19 (`408c2ea`) by pull request #20 (`29775cd`); the project owner confirmed that it meets the first Phase 1 item in the status doc's Acceptance evidence (the gold set frozen and versioned, with its intra-rater agreement reported); the docs that record pull request #20 and that confirmation (`1b62449`), merged into `main` by pull request #21 (`626dca4`); and the project owner's ruling of AMB-29, which sets the run's context at 17,408 tokens for all three candidates. | `6f6e3ad` to `626dca4` |
| 2026-12-02 | AMB-29 closed in the harness (`b261ed4`), and the cap sessions and the expected freeze hashes frozen on gold v1.0, harness milestone H5b's freeze on gold (`e8b76ca`), merged into `main` with the docs that record them and pull request #21 (`f4d9758`) by pull request #22 (`3605f7a`). | `b261ed4` to `3605f7a` |
| 2026-12-02 | The docs that record pull request #22 (`d6f1093`), merged into `main` by pull request #23 (`2128cd3`); the first real bake-off run, on the night of 2026-12-02; its report (2026-12-06), which pins nothing under rule 5; and the senior sponsor's choice, on 2026-12-06, to revisit D6 by a new signed decision, with no runtime pin. | `d6f1093` to `2128cd3` |
| 2026-12-06 | The docs that record pull request #23, the first real bake-off run, its report and the senior sponsor's choice to revisit D6 (`74c6146`), with two fix-ups (`a7f4291`, `fa4f1b1`), merged into `main` by pull request #24 (`78baf22`); and the new signed D6 decision of 2026-12-07 ([DECISIONS #58](DECISIONS.md#58-d6-revisited-a-second-bake-off-run-under-a-new-criteria-note-s4)): nothing pinned now, and a second bake-off run with Qwen3-4B and Qwen3.5-4B only (Qwen3-8B dropped), on prompts redeveloped on non-gold synthetic material only and gated on a fresh sealed held-out set in place of gold v1.0, under criteria note S4, still to be signed. | `74c6146` to `78baf22` |
| 2026-12-07 | The new signed D6 decision ([DECISIONS #58](DECISIONS.md#58-d6-revisited-a-second-bake-off-run-under-a-new-criteria-note-s4)), with the docs that record it and pull request #24 (`8eea666`), merged into `main` by pull request #25 (`71a8d74`). | `8eea666` to `71a8d74` |
| 2026-12-07 to 12-14 | The docs that record pull request #25 (`4442636`), merged into `main` by pull request #26 (`d12f5c8`); and the README's quick start, rewritten for a fresh clone, with its Docker notes corrected after a second fresh-clone check and a security review (`25a0aab` to `3e6412f`), merged into `main` by pull request #27 (`1e036fd`). | `4442636` to `1e036fd` |

Sprint and tier labels come from commit subjects and from the sprint table
that CLAUDE.md held until `0ea4ddd`. The historical Sprint 1-4 view is
files 01-10, listed in [00-index.md](00-index.md);
[10-current-status.md](10-current-status.md) is that set's sprint-by-sprint summary.
Per-change detail is in [CHANGES.md](CHANGES.md).

---

## Where the project is now

**Sprint 7 is the Fact-Check Agent**: claim extraction with an open-source
language model, evidence retrieval, and verdicts that cite their evidence
(the Sprint 7 row of the sprint table that CLAUDE.md held until `0ea4ddd`,
line 90 at `c86f0fc`). It is planned, not built. The plan has eight phases,
0 to 7 (source plan v1.1, 2026-09-04, named in
[FACT-CHECK-AGENT-STATUS.md](FACT-CHECK-AGENT-STATUS.md) lines 13-14; "Phases
0–7" in the same row).

- **Phase 0, contract and scope lock**, is complete (signed 2026-10-19).
  It shipped no application code. Its outputs are written policies and a signed decision
  register ([FACTCHECK-AGENT-PHASE-0.md](FACTCHECK-AGENT-PHASE-0.md) lines
  6-8).
- **Phase 1 is measurement.** Implementation starts in Phase 2
  ([FACTCHECK-AGENT-PHASE-0.md](FACTCHECK-AGENT-PHASE-0.md) lines 1149-1150).
- **No Sprint 7 application code exists at HEAD.** `git grep` finds no
  `/v2/fact-check` route, `fact_check_report` or agent master flag under
  `app/`.

While Phase 0 was open, engineering landed small fixes to the existing
service that needed no pending decision, one milestone at a time, smallest first
([FACT-CHECK-AGENT-STATUS.md](FACT-CHECK-AGENT-STATUS.md) *In progress*):

| Milestone | Commits | What changed |
|---|---|---|
| M1 | `c1b35d9`, `cedfe96` | Outbound request URLs kept out of the logs. |
| M2 | `9aff207` | A malformed reply from a fact-check provider ends as "source unavailable" for that claim, never a verdict or a server error. |
| M3 | `dc03a44` | Currency-rate provider errors are named instead of failing silently. |
| M4 | `8e51a94` | Over-long numbers in a transcript no longer cause a server error on either fact-check path. |
| M5 | `1dbfac7` | The claim detector no longer reads names, ages and counts as prices, and reads common price and currency phrasing ("1 USD = 280 PKR", "95k"). |
| M6 | `dc9caf3` | Text outside Latin-1 no longer fails the PDF report: common punctuation maps to its nearest Latin-1 form and any other character prints as "?". |
| M7 | `dbae452` | Tech debt: the keyword rules for flags, intents and email suggestions match whole words only, so "er" no longer matches inside "internet". |

`7b25b3f` also moved three pre-commit checks to run through `python -m`,
because Windows Application Control blocked their generated `.exe` launchers
on a development machine (commit message of `7b25b3f`; day-to-day practice is
in [WORKFLOW.md](WORKFLOW.md)). Alongside the milestones, engineering landed
a set of security and reliability fixes from a review, 2026-10-16 to
2026-10-17 (`ff874de` to `3bf7506`; listed in [CHANGES.md](CHANGES.md)). On
2026-10-17 the project owner decided the review items that had waited on an
owner decision, and those fixes landed as small commits (`dc97a84` to
`45a5b22`; [DECISIONS.md](DECISIONS.md) #33 to #49). Some partner-team items
and one operations item are parked and tracked privately.

Phase 0 is complete and Phase 1 is under way. The gold set is frozen as
v1.0 (200 synthetic items, `6f6e3ad`, merged into `main` by pull request
#20, `29775cd`; [DECISIONS.md](DECISIONS.md) #52 let labelling start
before the rest of Phase 1), after the project owner's blind re-label of
40 items gave kappa 1.0 on checkability, against a bar of 0.6. On
2026-12-01 the project owner confirmed that it meets the first Phase 1
item in the status doc's *Acceptance evidence* (the gold set frozen and
versioned, with its intra-rater agreement reported), so one of Phase 1's
six counted plan bullets is done. The bake-off harness in
`app/evaluation/bakeoff/`,
evaluation tooling rather than application code
([D6-CRITERIA-NOTE-S2.md](D6-CRITERIA-NOTE-S2.md) section 11 item 9), has its
scoring, its model-server client and its runner, and it can score a stored run
and write its report (`ad6b79e`, merged by pull request #10). It also reads
the machine evidence that gate M needs and can start a schedule from Python
(`7f91130`, merged by pull request #12). Pull request #14 (`bec15ec`)
merged the loader for the frozen inputs, the run command line and a
wrapper that keeps gold data on the host (`feee39a`, the code of milestone
H5a), the claim-fidelity metrics (`b69e580`) and the signed D6 criteria
note S3 (`0ed28b3`). H5a's frozen inputs that need no gold data (the
prompts, the retry wording, the reasoning probe and the warm-up
conversation, with the hash file that pins them) and the synthetic dev
set the prompts were developed on followed in `a67178a`, merged by
pull request #16 (`0138099`); with them H5a is complete and all of it
is on `main`. When the report code (`ad6b79e`) and the machine code
(`7f91130`) were committed, no model or server had run through them, and
no bake-off had run. Gold v1.0 was not
frozen in time for 2026-11-30, so the project owner chose the plan's
fallback on 2026-11-27: the deliverable for that date is a demo alone,
on synthetic transcripts and fictional sources, on a model that is not
pinned and labelled "no bake-off, no pin"
(`1f6d793`, also evaluation tooling, merged by pull request #14). The
project owner accepted the demo on 2026-11-28. Harness milestone H5b is
complete: on 2026-12-01 the project owner ruled AMB-29, setting the
run's context for all three candidates at 17,408 tokens from the real
v1.0 requests; S3's q8_0 KV cache stood at that context, and no new
signed note was needed for the first run. The cap-session list and the
expected freeze hashes are frozen on gold v1.0 (`e8b76ca`, merged into
`main` by pull request #22, `3605f7a`), checked byte for byte and
approved by the project owner. The first real
bake-off run ran on the night of 2026-12-02. Its report (2026-12-06)
pins nothing under rule 5 of the signed D6 criteria note, and on
2026-12-06 the senior sponsor chose to revisit D6 by a new signed
decision, with no runtime pin ([DECISIONS.md](DECISIONS.md) #57).
On 2026-12-07 the senior sponsor took that decision
([DECISIONS.md](DECISIONS.md) #58; `8eea666`, merged into `main` by
pull request #25, `71a8d74`): nothing pinned now, and a second
bake-off run with Qwen3-4B and Qwen3.5-4B only (Qwen3-8B dropped), on
prompts redeveloped on non-gold synthetic material only and gated on a
fresh sealed held-out set in place of gold v1.0. Phase 2 may proceed
with Phase 1 shown as not complete. Still to come are those prompts,
that held-out set and criteria note S4, which fixes them and is signed
before any held-out row reaches a model; any later run first stops the
WSL VM swapping ([FACT-CHECK-AGENT-STATUS.md](FACT-CHECK-AGENT-STATUS.md),
*Next milestone*). Some values are still open
([FACTCHECK-AGENT-PHASE-0.md §8](FACTCHECK-AGENT-PHASE-0.md#8-exit-checklist)).
`main` is at `1e036fd`: pull request #26 (`d12f5c8`) merged the docs
that record pull request #25, and pull request #27 (`1e036fd`,
2026-12-14) merged the README's quick start, rewritten for a fresh
clone; under `app/`, pull request #27 changes only the docstring of
`app/insight_main.py`.

For live progress, the next milestone and its acceptance checks, read
[FACT-CHECK-AGENT-STATUS.md](FACT-CHECK-AGENT-STATUS.md). This doc does not
track progress.

---

## What is blocked, and why

General summary only. The live list is
[FACT-CHECK-AGENT-STATUS.md › Blockers](FACT-CHECK-AGENT-STATUS.md#blockers);
decision status is in the
[register](FACTCHECK-AGENT-PHASE-0.md#1-decision-register).

| Blocked | Why | Who can unblock it | Read more |
|---|---|---|---|
| Sprint 7 work after the Phase 1 start | Phase 0 is complete and Phase 1 is under way ([DECISIONS.md](DECISIONS.md) #51, #52). Some values were left open at the sign-off, and each must be set before the phase that uses it. D5's provisional run deadline was set on 2026-10-28 ([DECISIONS.md](DECISIONS.md) #54); still open are the runner and admission defaults that follow from that deadline, the U7 report state, the U9 data volume and deployment recipe, the §6.3–§6.5 limits and provider terms, and the Java action layer team's acknowledgement of §3. | The project owner; the Java action layer team for the §3 acknowledgement | [PHASE-0 §8](FACTCHECK-AGENT-PHASE-0.md#8-exit-checklist), [Blockers](FACT-CHECK-AGENT-STATUS.md#blockers), [Register](FACTCHECK-AGENT-PHASE-0.md#1-decision-register) |
| Urdu and Arabic recommendations (N4b) | Language routing is built and tested (`app/agent_brain/extraction/language.py` lines 34-51; `c2fadaa`, `9ac7487`), but every vocabulary table holds English only. Filling them needs native speakers, because guessed terms would produce confident false positives in recommendations. | Product, by deciding who supplies and reviews the vocabulary (decision L1) | [N4B-MULTILINGUAL-STRATEGY.md §7](N4B-MULTILINGUAL-STRATEGY.md#7-open-decisions) |
| Callback signature v2 | The Python side shipped in `a54944b`. The Java side is outstanding, and it lives in the separate Java service, so no work in this repo can finish it. | Java action layer team | [JAVA-CALLBACK-V2.md](JAVA-CALLBACK-V2.md) |

Checking currency-rate claims is no longer blocked. The project owner chose
a new provider on 2026-10-17: ExchangeRate-API's open access service at
open.er-api.com, which needs no key, allows commercial use and receives only
the base currency code (`app/insights/core/factcheck/source_clients/forex_client.py`
lines 1-10; `45a5b22`; [DECISIONS.md](DECISIONS.md) #48;
[DATA-FLOW.md](DATA-FLOW.md)).

Security controls and known limitations, in general terms, are in
[SECURITY.md](SECURITY.md).

---

## Terms used in this doc

| Term | Meaning here |
|---|---|
| Sprint | A planned block of work; the sprint table that CLAUDE.md held until `0ea4ddd` listed Sprints 1-7. |
| Tier | A hardening, test-coverage, clean-up or deferred-work pass outside the sprint plan (Tiers 1, 2, 3, S and N). |
| N4b | The Tier N item for Urdu and Arabic (multilingual) support ([TIER-N-PLAN.md](TIER-N-PLAN.md) line 15). |
| Phase | One of the eight steps, 0 to 7, of the Sprint 7 plan. |
| Milestone (M1, M2, ...) | One small fix, made one at a time while Phase 0 was open. M1 to M6 are prerequisite fixes; M7, done, was tech debt. |
| Decision register | [FACTCHECK-AGENT-PHASE-0.md §1](FACTCHECK-AGENT-PHASE-0.md#1-decision-register): the Sprint 7 decisions (D1-D10, D3b, D10-T and U1-U10), each with an owner role. |
| L1-L5 | The N4b multilingual decisions in [N4B-MULTILINGUAL-STRATEGY.md §7](N4B-MULTILINGUAL-STRATEGY.md#7-open-decisions). |
| Agent Brain | The rule-based recommendation layer in `app/agent_brain/` (Sprint 6). |
| Gold set | Labelled examples used to measure the fact-check agent's accuracy. |

---

## Related docs

| Doc | Use it for |
|---|---|
| [CLAUDE.md](../CLAUDE.md) | AI-assistant brief: rules, traps, test commands |
| [README.md](../README.md) | Public overview and quick start |
| [FACT-CHECK-AGENT-STATUS.md](FACT-CHECK-AGENT-STATUS.md) | Live Sprint 7 status |
| [FACTCHECK-AGENT-PHASE-0.md](FACTCHECK-AGENT-PHASE-0.md) | Phase 0 contract and the decision register |
| [DECISIONS.md](DECISIONS.md) | Decisions made so far, with links to the register |
| [CHANGES.md](CHANGES.md) | What changed, commit by commit |
| [WORKFLOW.md](WORKFLOW.md) | How work is done in this repo |
| [00-index.md](00-index.md) | Start page of the docs: the maintained documents, a reading order, and the historical Sprint 1-4 handoff set (files 01-10) |
