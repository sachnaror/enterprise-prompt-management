# Architecture and Governance Design

## Operating model

The registry is the system of record for prompt metadata and release labels. Prompt content is versioned immutably. A change flows through `Draft -> In Review -> Approved -> Staging -> Production`; release promotion requires an approved version and an evaluation result meeting the configured quality gate. Rollback moves an environment label to a prior approved version; it does not delete history.

## Layers

```text
Bootstrap / Vanilla JS portal
          |
FastAPI API and demo-role policy checks
          |
Prompt Registry | Workflow | Release | Evaluation | Observability | Audit
          |
SQLite demo repository
          |
Future adapters: PostgreSQL, Arize Phoenix/OpenInference, Arize Cloud, LLM providers
```

## Core entities

| Entity | Enterprise responsibility |
| --- | --- |
| Prompt | Stable business identity, owner, purpose, risk, consuming applications |
| Prompt version | Immutable template, model settings, variable contract, lifecycle status |
| Approval | Reviewer decision, rationale, timestamp, version-specific evidence |
| Release label | Environment-to-version routing pointer; enables instant rollback |
| Golden case | Versioned expected behavior and evaluation input |
| Evaluation run | Reproducible version, dataset, score, gate decision and metrics |
| Trace/span | Execution lineage across prompt render, provider call and evaluator |
| Audit event | Append-only governance evidence of actor, action, rationale and object |

## Arize/Phoenix integration boundary

`app/main.py` currently writes Demo Observability Mode records locally. A production adapter would emit OpenInference/OpenTelemetry spans around render, model invocation and evaluator work, then export to Phoenix or Arize Cloud. The portal fields—trace ID, span, prompt version, model, token counts, latency, outcome and evaluator score—are chosen to make that mapping demonstrable. No current UI metric is represented as externally observed telemetry.

## Governance controls demonstrated

- named owner and business purpose per prompt
- variable contract with sensitive-data classification
- version immutability and audit history
- separated author/reviewer roles in demo policy
- evaluation evidence before release
- environment labels and rollback rather than destructive edits
- transparent local/demo observability boundary

