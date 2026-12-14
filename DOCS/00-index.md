# VoiceIQ Documentation

> Start page of the VoiceIQ docs. The first table below lists the maintained documents; nine of them (CONTEXT, EXPLANATION, ARCHITECTURE, SYSTEM, FEATURES, SECURITY, DECISIONS, WORKFLOW and CHANGES) name, on their first line, the date and commit they were last verified against the repository. Files 01–10 are frozen Sprint 1–4 snapshots, kept for history; they are not current. Current state: [`README.md`](../README.md#project-status) (*Project status*), [`DOCS/FACT-CHECK-AGENT-STATUS.md`](FACT-CHECK-AGENT-STATUS.md), and [`CLAUDE.md`](../CLAUDE.md) for AI assistants. New to the project? See [Where to start](#where-to-start).

## Current documents (maintained)

These documents are kept current (files 01–10, further down, are the frozen Sprint 1–4 handoff):

| File | Purpose |
|------|---------|
| [`CONTEXT.md`](CONTEXT.md) | Background for humans: purpose, stakeholders by role, history and timeline, current phase, what is blocked and why. |
| [`EXPLANATION.md`](EXPLANATION.md) | Plain-English guide for a business reader: one example call from upload to report, what each output means, glossary of internal codes. |
| [`ARCHITECTURE.md`](ARCHITECTURE.md) | Current code structure: components, data flow, fault boundaries, extension points (Sprint 7 parts marked planned, not built). `02-architecture.md` is the historical view. |
| [`SYSTEM.md`](SYSTEM.md) | Runtime view: entry points, ports, Docker and compose, every setting and its default, data stores, external services, logging, CI. |
| [`FEATURES.md`](FEATURES.md) | Feature catalogue: shipped / partial / planned, with endpoint or flag, default and known limits. |
| [`SECURITY.md`](SECURITY.md) | Security controls in place, how to report a vulnerability, secrets handling, known limitations in general terms. |
| [`DECISIONS.md`](DECISIONS.md) | Every decision taken so far, with context, consequence, date and commit; open decisions link to the register. |
| [`WORKFLOW.md`](WORKFLOW.md) | How work is done: branch, venv, tests, lint, pre-commit hooks, commit rules, the milestone loop, what to update after each milestone. |
| [`CHANGES.md`](CHANGES.md) | Changelog backfilled from git, newest first, grouped by sprint, tier and milestone. |
| [`FACT-CHECK-AGENT-STATUS.md`](FACT-CHECK-AGENT-STATUS.md) | Live status of the Sprint 7 fact-check agent: phase, progress, blockers, next milestone. |
| [`FACTCHECK-AGENT-PHASE-0.md`](FACTCHECK-AGENT-PHASE-0.md) | Sprint 7 Phase 0 contract and the decision register (§1) — the only place decision status is recorded. |
| [`D3-GOLD-SET-BRIEF.md`](D3-GOLD-SET-BRIEF.md) | Scoping brief for decision D3 (gold-set owner and resourcing). |
| [`GOLD-SET-LABELLING-GUIDE.md`](GOLD-SET-LABELLING-GUIDE.md) | Labelling guide for the Phase 1 gold set (Layers A and B, synthetic, English); the data is in `app/evaluation/gold/`. |
| [`DATA-FLOW.md`](DATA-FLOW.md) | Every point where data leaves the host. |
| [`SECURITY-HARDENING-PLAN.md`](SECURITY-HARDENING-PLAN.md) | Tier S security hardening record. |
| [`TIER-N-PLAN.md`](TIER-N-PLAN.md) | Tier N plan (N1–N4b). |
| [`N4B-MULTILINGUAL-STRATEGY.md`](N4B-MULTILINGUAL-STRATEGY.md) | Urdu/Arabic support strategy and its decisions (L1–L5). |
| [`JAVA-CALLBACK-V2.md`](JAVA-CALLBACK-V2.md) | Timestamp-bound callback signature; Java-side work outstanding. |

## Sprint 1–4 handoff package

Files 01–10 were the canonical handoff package for the **VoiceIQ Insight Service** at the end of Sprint 4. They documented the system as it existed then — every engine, every model, every endpoint, every persistence and configuration knob, every test, every container concern. They did **not** contain forward-looking roadmap items or speculative work; that was intentional and was left for the receiving developer to define.

Files 01–10 were organised so they could be read top-to-bottom by a senior engineer joining the project at the end of Sprint 4, or used as a reference once the codebase was loaded. To start today, use *Where to start* below.

| # | File | Purpose |
|---|------|---------|
| 01 | [`01-overview.md`](01-overview.md) | What the system is, where the Insight Service sits in the larger pipeline, and the design principles every engine follows. |
| 02 | [`02-architecture.md`](02-architecture.md) | Module topology, dependency direction, request lifecycle from HTTP entry to persisted bundle, and the data contract between layers. |
| 03 | [`03-data-models.md`](03-data-models.md) | Every Pydantic model used at the API edge, in analytics, signals, insights, escalation, inconsistency, and persistence. |
| 04 | [`04-engines.md`](04-engines.md) | Per-engine deep dive: validator, normalizer, analytics, signal aggregation, timeline, scoring, summary, escalation, inconsistency, rule engine. Every detector, every threshold, every score component. |
| 05 | [`05-api-reference.md`](05-api-reference.md) | Every HTTP route, request/response shape, status semantics, error contract, and `curl` examples. |
| 06 | [`06-persistence-and-config.md`](06-persistence-and-config.md) | Settings system, environment variables, SQLAlchemy engine wiring, ORM model, repository contract, schema bootstrapping. |
| 07 | [`07-developer-setup.md`](07-developer-setup.md) | Cloning, Python environment, dependency install, running locally with `uvicorn`, hitting the service from Postman, Swagger UI. |
| 08 | [`08-deployment.md`](08-deployment.md) | Multi-stage Dockerfile, build and run commands, healthcheck, volume mounting, environment overrides for staging/prod. |
| 09 | [`09-testing.md`](09-testing.md) | Test layout, fixtures, what each test asserts, how to run the suite, and the pass count at the end of Sprint 4. |
| 10 | [`10-current-status.md`](10-current-status.md) | Sprint-by-sprint history of what had been delivered by the end of Sprint 4, including the escalation and inconsistency engines added in Sprint 2. |

## Where to start

New to the project? Read in this order:

1. [`README.md`](../README.md): what the service does, how to run it, and its [*Project status*](../README.md#project-status).
2. [`FACT-CHECK-AGENT-STATUS.md`](FACT-CHECK-AGENT-STATUS.md): where Sprint 7, the fact-check agent, stands.
3. [`CONTEXT.md`](CONTEXT.md) for background, then [`EXPLANATION.md`](EXPLANATION.md), [`ARCHITECTURE.md`](ARCHITECTURE.md), [`SYSTEM.md`](SYSTEM.md), [`SECURITY.md`](SECURITY.md) and [`DECISIONS.md`](DECISIONS.md).

Files 01–10 are historical snapshots of the Sprint 1–4 handoff, not the current state. Their claims were derived from the source files in `app/insights/` when they were written, and the code has changed since; for anything current, use the maintained documents above.
