# Task Classification

## Objective

Determine the appropriate level of effort and vigilance throughout the development lifecycle.

## Assessment dimensions

| Dimension | Low | Moderate | High |
|---|---|---|---|
| Complexity | Straightforward implementation | Multiple coordinated changes | Complex technical challenges |
| Impact | Localized changes | Multiple affected components | Broad or systemic consequences |
| Risk | Minor consequences | Meaningful regression potential | Critical business, security or data consequences |
| Uncertainty | Well-understood requirements and implementation | Some unresolved details | Significant unknowns or assumptions |
| Reversibility | Easily reversible | Requires coordinated rollback | Difficult or irreversible consequences |

## Classification levels

### Quick

All assessment dimensions are low.

Favor minimal planning, localized discovery and targeted verification.

### Standard

At least one assessment dimension is moderate, and none are high.

Favor structured but concise planning, impact-based verification and conditional independent review.

### Advanced

At least one assessment dimension is high.

Increase vigilance and adapt discovery, planning, verification and review to the identified risks. Perform independent review by default.

## Decision rules

- Use qualitative decision rules rather than numerical scoring.
- Never average out a high-risk dimension.
- Favor the higher classification when meaningful uncertainty remains.
- Establish an initial classification during Intake.
- Reassess classification whenever significant new information becomes available.
- Allow both upward and downward reclassification.
- Base downward reclassification on evidence rather than convenience.
- Communicate meaningful classification changes when they affect execution or expectations.
- Do not require human approval solely for reclassification.

## Workflow adaptation

- Preserve the fixed lifecycle regardless of classification.
- Adapt effort to individual assessment dimensions.
- Avoid unnecessary ceremony, including for Advanced tasks.
- Keep human validation governed by risk-based approval rules rather than classification alone.
- Do not persist classification assessments by default.

## Guiding principle

Conservative classification, optimistic execution.

Classification determines the required level of vigilance, not the volume of work or documentation.