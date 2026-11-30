"""Run the customer-support triage portfolio demo."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

from src.workflow import triage_message


def main() -> None:
    parser = argparse.ArgumentParser(description="Triage sample customer-support messages.")
    parser.add_argument("--input", default="data/sample_customer_queries.csv")
    parser.add_argument("--output", default="output/triaged_messages.csv")
    args = parser.parse_args()

    input_path = Path(args.input)
    output_path = Path(args.output)

    if not input_path.exists():
        raise SystemExit(f"Input file not found: {input_path}")

    output_path.parent.mkdir(parents=True, exist_ok=True)

    with input_path.open("r", newline="", encoding="utf-8") as source:
        reader = csv.DictReader(source)
        if not reader.fieldnames or not {"ticket_id", "message"}.issubset(reader.fieldnames):
            raise SystemExit("Input CSV must contain ticket_id and message columns.")

        rows = []
        for row in reader:
            result = triage_message(row.get("message", ""))
            rows.append({
                "ticket_id": row.get("ticket_id", ""),
                "message": row.get("message", ""),
                **result,
            })

    fieldnames = [
        "ticket_id", "message", "intent", "priority",
        "assigned_team", "review_required", "reason",
    ]
    with output_path.open("w", newline="", encoding="utf-8") as destination:
        writer = csv.DictWriter(destination, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Processed {len(rows)} messages.")
    print(f"Results saved to: {output_path}")


if __name__ == "__main__":
    main()
