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
