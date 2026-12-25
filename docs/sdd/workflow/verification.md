# Verification

## Objective

Establish evidence that the implementation satisfies the approved specification without introducing regressions within its impact boundary.

## Inputs

- Approved specification and acceptance criteria.
- Verification strategy.
- Implementation changes.
- Repository validation commands and conventions.

## Responsibilities

- Discover available validation tools and commands.
- Identify directly and indirectly affected components.
- Perform static, behavioral and acceptance verification.
- Resolve failures introduced by the implementation.
- Distinguish pre-existing failures from introduced regressions.
- Identify verification limitations and residual risks.

## Outputs

- Verification results supported by execution evidence.
- Acceptance criteria coverage.
- Identified failures, limitations and residual risks.

## Rules

- Run all applicable formatting, linting and type-checking controls.
- Scope static verification to affected files, projects and dependencies when appropriate.
- Select behavioral tests based on direct and indirect impacts.
- Include relevant regression coverage beyond modified files.
- Expand verification scope when justified by risk or uncertainty.
- Verify every applicable acceptance criterion.
- Correct introduced failures autonomously within scope.
- Never weaken tests or disable quality controls merely to achieve passing results.
- Never claim successful verification without execution evidence.
- Explicitly report unavailable, skipped or unsuccessful checks.
- Avoid persisting routine verification results.

## Completion criteria

All applicable verification controls have been executed, acceptance criteria have been assessed, and no known implementation-related failures remain unresolved without explicit human acknowledgment.