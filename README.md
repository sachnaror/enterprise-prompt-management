# Enterprise Prompt Management Control Center

An offline-first, demo-ready reference implementation for governing enterprise prompts. It demonstrates a central registry, immutable versions, role-aware approvals, release promotion, rollback, evaluation against golden datasets, auditability, and Arize Phoenix-compatible observability concepts without requiring a cloud account, an LLM key, or a browser CDN.

## Run locally

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000`. The seeded database is created at `data/control_center.db` on first run. Resetting the demo only requires deleting that one file while the app is stopped.

Verify the core governed workflow without a network connection:

```bash
.venv/bin/python tests/smoke_workflow.py
```

## Demo storyline (10–15 minutes)

1. Open **Dashboard**: show governed inventory, releases, quality gate, and observability signal.
2. Open **Prompt Registry**: select *Home Inspection Finding Generator* and explain its owner, variables, production label, and consumers.
3. Open **Version Control**: compare the approved version with its draft and point to immutable history and audit events.
4. Open **Evaluation Lab**: run a deterministic golden-dataset evaluation; explain the release gate and experiment evidence.
5. Switch to **Reviewer**, approve the pending draft, then use **Release Manager** to promote it to staging or production.
6. Use **Rollback** to restore the known-good production version. The audit log captures the action.
7. Open **Observability**: inspect a trace, span timeline, prompt version, tokens, latency, evaluation score, and a simulated failure. Explain that this is local Demo Observability Mode, architected to map to Arize Phoenix/OpenInference.

## Truthful observability boundary

No telemetry is sent to Arize Cloud and no LLM is called. The **Demo Observability Mode** creates deterministic local execution, span, token, latency, and evaluation records. Its trace/event schema and provider adapter boundary show where Arize Phoenix/OpenInference instrumentation would be enabled in a connected deployment.

## Milestones

The project is delivered as eight independently demoable milestones. Current status and decisions are kept under [`.context-memory`](.context-memory/QUICK_CONTEXT.md).

1. Foundation, architecture, dashboard, seeded enterprise domain
2. Prompt registry, templates, variables, ownership, consumers
3. Immutable versions and role-aware workflow
4. Release labels, production promotion, and rollback
5. Golden datasets, deterministic evaluation harness, comparison evidence
6. Local Phoenix-compatible observability and trace explorer
7. Governance controls, audit evidence, and reports
8. Demo polish, tests, documentation, and future integration seams

## Delivery Status and Optional Phase 2

> **Decision point for stakeholders:** The initial eight-milestone demo prototype is complete and runnable. Phase 2 is an optional decision to evolve the prototype into a broader enterprise-ready capability; it is not represented as complete in the current demo.

### What the current demo achieves

| Milestone | Status | Demonstrated capability |
| --- | --- | --- |
| 1. Foundation | Complete | FastAPI, SQLite, architecture, enterprise dashboard, and fictional insurance domain data |
| 2. Registry | Complete for demo | Prompt registry, templates, variables, owners, risk, and consumers |
| 3. Versioning and approval | Complete for demo | Immutable versions, lifecycle states, and role-aware approval |
| 4. Release and rollback | Complete | Development, Staging, Production labels; promotion and rollback |
| 5. Evaluation | Complete for demo | Golden dataset, deterministic evaluation run, quality gate, and comparison evidence |
| 6. Observability | Complete in local demo mode | Traces, spans, latency, tokens, failures, version attribution, and evaluation score |
| 7. Governance | Complete for demo | Audit trail, release controls, governance panel, and readiness view |
| 8. Polish and handoff | Complete | Documentation, runbook, Arize/Phoenix briefing, context memory, and workflow smoke test |

The automated local workflow smoke test covers evaluation, Reviewer approval, staging promotion, production rollback, governance audit retrieval, and observability retrieval.

### Phase 2: enterprise-ready implementation options

The following are intentionally outside the current offline-first demo scope and can be prioritised if stakeholders approve Phase 2:

- Real local Phoenix or Arize Cloud instrumentation/exporter, instead of the current clearly labelled local Demo Observability Mode.
- An LLM/provider adapter for OpenAI-compatible services, Claude, Gemini, Azure OpenAI, or other approved providers.
- Full UI/API authoring for prompts, versions, variable contracts, golden datasets, and dataset imports.
- A Prompt Playground with variable rendering and side-by-side experiment comparison.
- Per-test-case evaluation evidence, evaluator configuration/versioning, and richer experiment analysis.
- Model registry, provider settings, model-routing policy, cost calculation, and execution controls.
- Production authentication, SSO, persistent RBAC, configurable approval routing, and a policy engine.
- SQLAlchemy 2, Alembic, PostgreSQL, background jobs, structured logging, deployment configuration, and operational hardening.
- Report exports, alerts, drift thresholds, retention controls, settings, notifications, and browser-level end-to-end testing.

## Optional Demo Deployment: Firebase Hosting + Cloud Run

For a shareable demonstration URL, this application can be deployed using **Firebase Hosting + Google Cloud Run**:

```text
Firebase Hosting
        ↓ HTTPS rewrite
Google Cloud Run
        ↓
FastAPI application and demo UI
```

This is the recommended deployment shape for the current application because Firebase Hosting provides the public HTTPS URL while Cloud Run runs the Python/FastAPI backend and its interactive API workflow. Firebase Hosting alone would only serve static files and would not run the current registry, approval, evaluation, rollback, or audit APIs.

This is an **optional, demo-only deployment choice**. It can be done under a personal Firebase/Google Cloud login if company credentials are not available, provided that only the fictional seeded data is deployed and no company data, credentials, policies, or customer information are introduced. Cloud Run usage requires a Cloud Billing account/Blaze plan association even where free usage quotas may apply; set a low maximum-instance limit and review billing before deploying.

The current SQLite file is appropriate for a short demonstration but is not durable Cloud Run database storage: instance restarts or scale events can reset changes. For Phase 2, replace it with a managed persistence option such as Cloud SQL for PostgreSQL. Firebase Hosting + Cloud Run therefore offers a practical path to share the current demo, while the local setup remains the simplest no-cost, no-cloud-dependency demonstration mode.
