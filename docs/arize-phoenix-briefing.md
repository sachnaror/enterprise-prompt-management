# Arize and Phoenix Briefing

## The concise explanation

Arize is an AI observability and evaluation platform. It helps teams answer: what did an LLM/agent execution do, which prompt/model/version was used, how did it perform, where did latency or cost rise, and did quality change in production? Phoenix is Arize's open-source, local-friendly observability and evaluation product. In this project it is an integration target, not a mocked claim of a live cloud connection.

## What to demonstrate conceptually

| Capability | What it answers | Control-center mapping |
| --- | --- | --- |
| Tracing | What happened during one execution? | Trace Explorer: render → invoke → evaluate spans |
| Prompt/version attribution | Which exact policy/template caused it? | Immutable PromptVersion ID and version number |
| Evaluation | Was the response acceptable? | Golden dataset score and promotion gate |
| Monitoring | Has production behavior shifted? | Latency, token, success and drift indicators |
| Testing | Does a candidate beat the baseline? | Experiment comparison by prompt version |

## Recommended connected architecture

```text
FastAPI request
  -> create OpenTelemetry/OpenInference trace
  -> span: prompt.render (template ID, version, variables policy)
  -> span: llm.invoke (provider, model, tokens, latency, error)
  -> span: evaluator.score (dataset/run/score)
  -> export locally to Phoenix or centrally to Arize Cloud
  -> correlate dashboards/alerts with the registry version and release label
```

Never attach raw sensitive policyholder data indiscriminately. Apply redaction/minimization before export, define trace-retention and access policies, and link telemetry to stable prompt/version IDs rather than embedding uncontrolled prompt metadata.

## A confident live-demo answer

If asked “is this connected to Arize?”, say: “This prototype deliberately runs without any external account. It demonstrates the trace and evaluation contract locally and clearly labels that mode. In production, we would enable an OpenInference/OpenTelemetry exporter to Phoenix for local/team use or Arize Cloud for centralized observability. The registry’s immutable version and release label become attributes on every trace, which lets us tie production behavior back to the prompt change that caused it.”

## Evaluation workflow

1. Curate a versioned golden dataset from representative, approved examples.
2. Evaluate a candidate prompt version and store the run, configuration, per-case outcomes and aggregate score.
3. Compare it with the production baseline; investigate regressions by category.
4. Enforce a documented promotion threshold and human review.
5. Monitor production traces by prompt version for failure rate, latency, cost/tokens and evaluator/feedback signals.
6. Alert, investigate and roll back the release label when evidence crosses policy thresholds.

