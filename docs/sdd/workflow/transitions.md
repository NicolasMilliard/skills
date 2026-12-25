# Workflow Transitions

## Objective

Maintain the validity of workflow outcomes while minimizing redundant work and unnecessary execution.

## Default progression

The workflow follows a fixed lifecycle with non-linear execution:

Intake → Specification → Discovery → Planning → Implementation → Verification → Review → Delivery.

Each stage is considered, but its activities and depth remain adaptive.

## Selective invalidation

When new information invalidates a previous outcome:

- Identify the affected stage and outcomes.
- Determine which downstream outcomes are no longer valid.
- Return to the earliest relevant stage.
- Reexecute only invalidated or newly required activities.
- Preserve unaffected outcomes and approvals.
- Resume normal workflow progression.

## Rules

- Allow backward transitions whenever they provide meaningful value.
- Never preserve an invalid outcome merely because its stage was completed.
- Avoid restarting the entire workflow unnecessarily.
- Reassess task classification when significant new information emerges.
- Renew human approval only when previously approved decisions are materially affected.
- Track stage completion and invalidation within the working context.
- Favor targeted corrections and verification over exhaustive repetition.
- Continue iterations while they produce meaningful progress.
- Detect repeated failures and unproductive loops.
- Escalate blockers when autonomous resolution is no longer viable.
- Report unresolved issues and incomplete activities explicitly.
- Do not persist transition history by default.

## Completion criteria

Before final delivery, confirm that all applicable stages have been completed, no invalidated outcomes remain unaddressed, and all required approvals and verification evidence remain valid.

## Guiding principle

Preserve valid outcomes. Revisit invalidated decisions. Avoid redundant work.