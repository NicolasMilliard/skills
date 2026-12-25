# Skill Architecture

## Objective

Provide a lightweight, adaptive, stack-agnostic SDD workflow compatible with the Agent Skills standard, Codex and Claude Code.

## Design principles

- Fixed lifecycle, adaptive depth.
- Conservative classification, optimistic execution.
- Autonomy by default, risk-based human oversight.
- Progressive disclosure.
- Minimal context and persistence by default.
- Prefer native capabilities over custom implementations.
- Maintain a single portable implementation.

## Directory structure

```text
skills/sdd/
├── SKILL.md
├── agents/
│   └── openai.yaml
└── references/
    ├── classification.md
    ├── human-validation.md
    ├── transitions.md
    ├── knowledge-management.md
    ├── intake.md
    ├── specification.md
    ├── discovery.md
    ├── planning.md
    ├── implementation.md
    ├── verification.md
    ├── review.md
    └── delivery.md
```

## Responsibilities

### SKILL.md

Act as the workflow orchestrator.

- Define the skill metadata and invocation policy.
- Establish mandatory rules and guiding principles.
- Define the fixed lifecycle and minimum requirements for each stage.
- Route agents to relevant reference files.
- Maintain workflow state.
- Define transition and completion requirements.

Keep the instructions concise. Do not duplicate detailed reference content.

### References

Provide focused, actionable instructions for individual stages and cross-cutting concerns.

Reference files are derived from the methodology specification in `docs/sdd/`. They should translate design decisions into operational instructions rather than reproduce the documentation verbatim.

### Agent configuration

Use agent-specific configuration only when necessary.

Keep workflow behavior independent of specific agent implementations, models, languages, frameworks and package managers.

## Invocation

The SDD workflow must be explicitly invoked by the user.

- Codex: `$sdd`
- Claude Code: `/sdd`

Support invocation with or without an initial task description.

When no task is provided, begin with Intake and ask the user what they want to accomplish.

Disable implicit invocation using the supported configuration mechanisms of each agent.

## Progressive disclosure

Keep minimum lifecycle requirements and essential cross-cutting rules in `SKILL.md`.

- Quick: load detailed stage references when complexity, risk or uncertainty warrants it.
- Standard and Advanced: load the relevant stage reference when entering that stage.
- Load cross-cutting references before making decisions that depend on them.
- Load knowledge-management instructions when temporary or durable persistence is being considered.

Avoid preloading all references, deeply nested reference chains and unnecessary repeated file reads.

Reassess reference requirements when the task classification changes.

## Workflow state management

Track the eight lifecycle stages using native task-management capabilities when available.

Supported logical states:

- `pending`
- `in_progress`
- `completed`
- `not_applicable`

Mark a stage as completed only when its completion criteria are satisfied.

Justify non-applicable stages. Return invalidated stages to pending and preserve unaffected outcomes.

Keep workflow state in the working context by default. Persist it only when justified by the temporary context policy.

Do not introduce a custom workflow engine or mandatory state files in V1.

## Independent review orchestration

Prefer native review capabilities when available and suitable.

- Codex: native code review.
- Claude Code: native code review.
- Fallback: an independent, read-only subagent.

Provide the reviewer with the approved specification, change scope, relevant repository conventions and verification evidence.

Preserve reviewer independence and wait for its findings before completing the Review stage.

Evaluate findings critically, resolve actionable issues and reverify affected behavior.

Report unavailable independent review capabilities explicitly.

Do not introduce a standalone code-review skill in V1 unless native capabilities prove insufficient.

## Knowledge management

Distinguish temporary working context from durable repository knowledge.

```text
harness/
├── workspace/
└── tasks/
```

### Temporary working context

Use `harness/workspace/` exceptionally when conversation context alone is insufficient to maintain continuity.

- Keep the directory excluded from Git.
- Persist only information necessary to resume the task.
- Avoid duplicating conversation history.
- Clean up completed task-specific artifacts during Delivery.

### Durable knowledge

Do not persist tasks by default.

Only retain knowledge that delivers concrete, long-term value to the repository.

Before creating documentation:

1. Search for existing related knowledge.
2. Prefer enriching existing documentation or ADRs.
3. Consolidate overlapping references.
4. Supersede obsolete documentation while preserving relevant knowledge.
5. Create new task documentation only when genuinely justified.

When a dedicated task reference is warranted, use this structure as a guideline:

- `spec.md`: functional requirements and constraints.
- `plan.md`: reusable technical approach.
- `execution.md`: significant discoveries, deviations and lessons learned.

Create only necessary files. Avoid routine task history and duplicated content.

When in doubt, do not persist.

## Portability and execution boundaries

- Respect repository conventions and user instructions.
- Discover available tools and validation commands dynamically.
- Prefer native agent capabilities without assuming their availability.
- Preserve the methodology when provider-specific capabilities differ.
- Respect environment permission boundaries.
- Never bypass approval mechanisms.
- Publish review-ready changes by default when authorized and supported.
- Never merge or deploy autonomously by default.

## V1 scope

The initial implementation should remain instruction-based.

Do not introduce mandatory scripts, external dependencies, application scaffolding, custom orchestration engines or automated installation systems.

Introduce additional mechanisms only when practical experimentation demonstrates their value.

## Validation

Validate the skill structure against the Agent Skills specification.

Evaluate behavior using representative tasks covering:

- Quick, Standard and Advanced classifications.
- Dynamic reclassification.
- Complete and ambiguous specifications.
- Conditional human approval.
- Selective workflow invalidation.
- Scope discipline.
- Impact-based verification.
- Independent review.
- Git and delivery boundaries.
- Selective knowledge persistence.

Prioritize observed workflow reliability over theoretical completeness.