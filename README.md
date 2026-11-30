# Customer Support Success — AI Workflow Demo

A portfolio project demonstrating a practical workflow for organizing customer-support messages, assigning transparent priority levels, and preparing examples for human review in an AI-assisted support environment.

> **Project status:** Demonstration / portfolio sample. The included messages are synthetic examples, not real customer records. This is not a production support system and does not call an external AI model.

## What it demonstrates

- Structured intake of customer messages from CSV
- Rule-based intent and urgency tagging with explainable reasons
- Suggested routing to a support queue
- A human-review flag for ambiguous or high-risk messages
- Export of a consistently labelled CSV for review or downstream evaluation

## Workflow

1. Read messages from `data/sample_customer_queries.csv`.
2. Normalize the message text.
3. Apply transparent keyword rules to estimate intent and priority.
4. Route each item to a suggested team.
5. Flag messages that should be reviewed by a person.
6. Save the results to `output/triaged_messages.csv`.

## Run locally

Requires Python 3.9 or newer. No third-party packages are required.

```bash
python app.py --input data/sample_customer_queries.csv --output output/triaged_messages.csv
```

## Example output fields

| Field | Meaning |
|---|---|
| `intent` | Billing, technical, delivery, cancellation, or general |
| `priority` | High, medium, or low rule-based estimate |
| `assigned_team` | Suggested support queue |
| `review_required` | Whether a human should check the classification |
| `reason` | Short explanation of the rule that fired |

## Important limitations

Keyword rules can miss context, sarcasm, spelling variations, and new issue types. Priority is only a triage suggestion, not a guarantee of customer impact. Review all high-priority, ambiguous, safety-related, or sensitive cases before taking action. Do not put real personal or payment information into the sample dataset.

## Possible next steps

- Add a labelled evaluation set and measure precision, recall, and F1 by intent.
- Compare rule-based labels with human annotations.
- Add disagreement tracking and an adjudication guide.
- Replace the demo rules with a model only after establishing a reliable evaluation process.

## Author

Portfolio demonstration by **Jannatul Firdows**.
