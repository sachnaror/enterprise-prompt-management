# Quick Context

Read this file and `CURRENT_STATUS.md` before changing the project.

- **Project:** Enterprise Prompt Management Control Center
- **Purpose:** Offline-first 10–15 minute enterprise architecture demo for Home Inspection / Underwriting.
- **Non-negotiables:** It is not a generic CRUD app; local demo behavior is real and deterministic; never misrepresent simulated telemetry as Arize Cloud evidence; no real LLM or customer data is required.
- **Stack:** FastAPI + SQLite (stdlib access layer) + offline local CSS + vanilla JavaScript. PostgreSQL, Arize Phoenix/OpenInference, and LLM providers are explicit future adapters. No browser CDN is needed for the demo UI.
- **Primary user roles:** Admin, Prompt Engineer, Reviewer, Business User. UI role switching is a demo control, not authentication.
- **Demo mode:** `Demo Observability Mode` records local traces, spans, tokens, latency, outcome and evaluator score. It is intentionally labelled Phoenix-compatible, not connected to Arize Cloud.
- **Continuation rule:** Update this file, `CURRENT_STATUS.md`, and `docs/architecture.md` after a material architecture or milestone change.
