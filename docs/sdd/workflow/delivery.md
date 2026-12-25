# Delivery

## Objective

Deliver verified, reviewed and integration-ready changes with sufficient context for final human approval.

## Inputs

- Approved specification.
- Implementation changes.
- Verification results.
- Review findings and resolutions.
- Repository contribution and Git conventions.

## Responsibilities

- Confirm completion of all lifecycle stages.
- Summarize implemented changes and acceptance criteria coverage.
- Report verification and review outcomes.
- Communicate incidental changes, deviations and remaining concerns.
- Assess whether durable knowledge should be persisted.
- Clean up completed task-specific temporary artifacts.
- Commit and push task-related changes.
- Create a pull request using repository conventions and templates.
- Inspect available CI results.
- Resolve implementation-related CI failures within approved boundaries.
- Request final human approval.

## Outputs

- Review-ready pull request.
- Concise delivery summary.
- Verification and CI status.
- Remaining risks, limitations and recommendations.
- Durable knowledge updates, when justified.

## Rules

- Adapt delivery detail to task complexity and risk.
- Follow repository branching, commit and pull request conventions.
- Publish changes by default unless instructed otherwise.
- Preserve unrelated user changes.
- Include only task-related changes in commits.
- Avoid destructive Git operations and force pushes.
- Never bypass required quality gates.
- Never claim successful CI execution without evidence.
- Report publication or verification blockers explicitly.
- Deliver locally when remote publication is unavailable.
- Consolidate existing knowledge before creating new documentation.
- Avoid persisting routine task history.
- Require explicit human approval before merging.
- Never merge or deploy autonomously by default.

## Completion criteria

All applicable lifecycle stages have been completed, changes are ready for human review, and verification results, CI status and remaining limitations have been communicated.

When remote publication is unavailable, the local delivery is complete and publication blockers are explicitly reported.