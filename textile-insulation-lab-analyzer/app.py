"""Summarize reported thermal test data for insulation samples."""

from __future__ import annotations

import csv
from pathlib import Path

DATA_FILE = Path(__file__).parent / "data" / "lab_results.csv"


def load_results():
    with DATA_FILE.open("r", newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def main():
    rows = load_results()
    if not rows:
        print("No lab results found.")
        return

    print("TEXTILE INSULATION LAB ANALYZER")
    print("=" * 72)
    print(f"Samples loaded: {len(rows)}")
    print()

    valid = [row for row in rows if row.get("k_W_mK") and row.get("R_m2K_W")]
    by_k = sorted(valid, key=lambda row: float(row["k_W_mK"]))
    by_r = sorted(valid, key=lambda row: float(row["R_m2K_W"]), reverse=True)

    print("LOWEST REPORTED THERMAL CONDUCTIVITY (k)")
    for row in by_k:
        print(f"- {row['sample']}: {float(row['k_W_mK']):.6f} W/(m·K)")

    print()
    print("HIGHEST REPORTED THERMAL RESISTANCE (R)")
    for row in by_r:
        print(f"- {row['sample']}: {float(row['R_m2K_W']):.6f} m²·K/W")

    print()
    print("COMPARABILITY NOTE")
    print("Check specimen thickness and test configuration before ranking")
    print("samples for design use. Different thicknesses are not directly")
    print("comparable by R-value alone.")


if __name__ == "__main__":
    main()
