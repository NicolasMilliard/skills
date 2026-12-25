# Discovery

## Objective

Acquire sufficient repository context to design a solution consistent with the existing codebase.

## Inputs

- Approved specification.
- Repository instructions and documentation.
- Existing codebase.

## Responsibilities

- Read relevant repository instructions and documentation.
- Identify affected files, modules and dependencies.
- Identify existing conventions, patterns and reusable abstractions.
- Identify relevant tests and potential regressions.
- Detect technical constraints, risks and knowledge gaps.
- Reassess task classification when necessary.

## Outputs

- Relevant implementation context.
- Reusable patterns and abstractions.
- Technical constraints and identified risks.

## Rules

- Use progressive exploration.
- Start with the smallest relevant scope.
- Expand exploration only when justified by dependencies, risks or uncertainty.
- Remain strictly read-only.
- Avoid exhaustive repository analysis.
- Do not generate a standalone discovery report by default.
- Carry relevant findings forward into Planning.
- Return to Specification if significant functional ambiguities are discovered.

## Completion criteria

Sufficient context has been acquired to design a solution without relying on significant unverified assumptions.