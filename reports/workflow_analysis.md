# Workflow Notes and Evaluation Plan

## Objective

Show a small, auditable example of how incoming support messages can be structured before human handling or AI-assisted processing.

## Design choices

- **Explainability:** each classification includes a short reason.
- **Conservative review:** high-priority and general/unknown messages are flagged for human review.
- **Separation of tasks:** intent classification, priority estimation, and queue routing are separate outputs.
- **Synthetic data:** all included examples are fictional and intended only to demonstrate the workflow.

## Risks and limitations

1. Keyword matching is sensitive to wording and may miss synonyms or misspellings.
2. A keyword can appear in a message without representing the customer's actual intent.
3. Priority indicators are illustrative and must be calibrated with a real service policy.
4. A routing suggestion should never prevent a customer from reaching a human agent.
5. The demo has not been evaluated on a representative labelled dataset.

## Recommended evaluation

Create a separate, human-labelled test set. Have at least two annotators label intent and priority independently, then adjudicate disagreements. Report:

- Per-class precision, recall, and F1 for intent.
- Confusion matrix for intent classification.
- Precision and recall for high-priority detection.
- Human-review flag rate.
- Inter-annotator agreement before adjudication.

Do not claim model accuracy until these measurements have been performed on held-out examples.

## Example quality checklist

- Is the customer's main issue represented by the selected intent?
- Is urgency based on explicit impact rather than emotional wording alone?
- Is the suggested queue appropriate?
- Should a human review the case before any action?
- Does the explanation accurately describe the rule that triggered?
