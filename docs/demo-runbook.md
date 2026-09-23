# 10–15 Minute Demo Runbook

## Opening: the business problem (1 minute)

“We have treated prompts as strings in application code. This control center treats each one as a governed enterprise asset: owned, versioned, evaluated, released, observable and reversible.”

## 1. Dashboard (1 minute)

Show the registry count, release posture and recent governance evidence. Explain that the environment labels route applications to a chosen immutable version—there is no production prompt text being edited in place.

## 2. Prompt Registry (2 minutes)

Open *Home Inspection Finding Generator*. Show the owner, business purpose, consumers and variable contract. Point out that `{{inspection_area}}`, `{{evidence}}`, `{{policy_rules}}` and `{{risk_tier}}` form a managed interface, like a data dictionary.

## 3. Version Control and approval (2 minutes)

Open v13. Explain that it is a draft/in-review change, not an overwrite of v12. Its reason, model settings, template, author and score are retained. Switch role to **Reviewer** and approve it. Switch back to Prompt Engineer first if you want to show separation of duties—the UI will reject that role's approval attempt.

## 4. Evaluation Lab (2 minutes)

Show the fictional golden set: roof, foundation, electrical, HVAC and water-damage cases. Run v13 evaluation. Explain that a release gate needs reproducible evidence against fixed cases, rather than someone saying a prompt “looks better.”

## 5. Release and rollback (2 minutes)

As Admin or Reviewer, stage v13, then promote it to production. Show that rollback is a pointer move to v12, the known-good baseline. No history is deleted and an audit event remains.

## 6. Observability / Arize (2 minutes)

Open the trace explorer. State the boundary first: **the current app is in local Demo Observability Mode; it does not claim to send data to Arize Cloud.** Then explain each record maps to a production trace: trace ID, prompt version, render span, model-invocation span, evaluator span, latency, token counts, score and error. Highlight the retained simulated failure.

## Close: enterprise value (1 minute)

“The platform creates a control plane around prompts. Teams can move faster because reusable templates and evaluation evidence are centralized; risk falls because promotion is governed, monitoring is version-aware, and rollback is immediate.”

