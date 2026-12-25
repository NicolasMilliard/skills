# Review

## Objective

Identify meaningful defects, regressions and maintainability issues before delivery through risk-based code review.

## Inputs

- Approved specification.
- Implementation changes.
- Verification results.
- Relevant repository conventions and constraints.

## Responsibilities

- Perform a systematic self-review.
- Determine whether an independent review is warranted.
- Orchestrate independent review when justified.
- Evaluate review findings against the specification and repository context.
- Resolve actionable findings.
- Perform targeted verification after corrections.

## Outputs

- Review findings.
- Applied corrections.
- Updated verification results.
- Remaining concerns and residual risks.

## Rules

- Perform self-review for every task.
- Trigger independent review based on complexity, risk and uncertainty.
- Delegate independent review to a dedicated reviewer when supported.
- Reuse the standalone code-review skill when available.
- Preserve reviewer independence by avoiding unnecessary implementation reasoning.
- Prioritize correctness, security, regressions and maintainability.
- Avoid speculative findings and subjective preferences.
- Evaluate findings critically rather than applying them blindly.
- Respect approved scope boundaries when addressing findings.
- Reverify affected behavior after corrections.
- Avoid unbounded review and correction loops.
- Report when independent review is warranted but unavailable.
- Do not require intermediate human review by default.
- Do not persist routine review results.

## Completion criteria

All required reviews have been completed, actionable findings have been addressed, relevant corrections have been verified, and remaining concerns have been identified for delivery.