# Textile Insulation Lab Analyzer

A separate architecture/materials-research portfolio project: a small Python tool for organizing and comparing thermal-conductivity test results from recycled textile and coir insulation samples.

## Research context

This demo is based on the type of material comparison used in research on recycled textile waste as building insulation. The included dataset contains reported sample values supplied for this portfolio exercise. It is not a new laboratory test and does not independently validate the reports.

## Features

- Stores sample names, test report references, test dates, mean test temperature, thickness notes, thermal conductivity (k), and thermal resistance (R).
- Ranks samples by reported thermal conductivity and resistance.
- Exports a simple comparison summary.
- Flags that results from different thicknesses or test configurations should not be treated as a like-for-like comparison.

## Run

Requires Python 3.9+ and uses only the Python standard library.

```bash
python app.py
```

The script reads `data/lab_results.csv` and prints a comparison summary.

## Data interpretation

Lower thermal conductivity generally indicates lower heat transfer through a material under the test conditions. Higher thermal resistance indicates greater resistance to heat flow for the tested specimen. Do not compare R-values across different thicknesses as though thickness were identical. Always check the original laboratory report, specimen conditioning, density, thickness, mean temperature, and test method before making a design decision.

## Dataset provenance

The CSV contains the reported values for PSG Tech COE InduTech reports 17983 (18 Nov 2026) and 18052 (24 Nov 2026), as provided for this portfolio demonstration. Values are reproduced as supplied; verify against the signed reports before formal publication.

## Future improvements

- Add thickness-normalized comparisons where the underlying specimen data supports it.
- Add uncertainty/error bars when repeat-test data becomes available.
- Import report data from a validated spreadsheet.
- Generate charts and a dissertation-ready comparison table.
