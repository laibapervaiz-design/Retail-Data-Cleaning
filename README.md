# Retail Data Cleaning Project

## 1. Project Overview
This project focuses on inspecting and cleaning simulated retail transaction records. The objective is to identify exact duplicate rows, invalid dates, missing unit prices, and inconsistent category formatting.

## 2. Input Data
- **File:** `data/raw/retail-sales-raw.csv`
- **Original records:** 525
- **Columns:** order_id, date, region, category, quantity, unit_price, unit_cost, returned

## 3. Tools and Setup
- Python 3
- Python standard libraries: `csv`, `datetime`, and `collections`
- No external Python packages are required.

Run commands from the project root directory:

```powershell
python scripts/inspect_data.py
python scripts/quality_check.py
python scripts/investigate_issues.py
python scripts/clean_data.py
python scripts/validate_data.py
```

## 4. Cleaning Decisions
- Removed exact duplicate rows while retaining one copy.
- Checked repeated order IDs for conflicting records. No repeated IDs with different records were found.
- Separated invalid-date records into an exceptions file.
- Preserved missing `unit_price` values as blank; no estimates or zero values were inserted.
- Standardized category names by trimming spaces and applying consistent capitalization.
- Preserved the original raw input file.

## 5. Results

| Metric | Result |
|---|---:|
| Original records | 525 |
| Exact duplicate copies removed | 25 |
| Unique records after deduplication | 500 |
| Clean records | 490 |
| Invalid-date exceptions | 10 |
| Missing unit prices in clean file | 7 |

## 6. Output Files
- `data/processed/retail-sales-clean.csv` — cleaned transaction records.
- `data/processed/retail-sales-exceptions.csv` — records with invalid dates.
- `reports/quality_log.csv` — data quality findings and actions.
- `reports/validation_results.csv` — validation test results.

## 7. Validation
Four validation tests were executed:
1. Clean record count: PASS.
2. No invalid dates in clean file: PASS.
3. Invalid-date exceptions count: PASS.
4. Standardized categories: PASS.

All four tests passed.

## 8. Assumptions and Limitations
- Exact duplicate rows were treated as duplicate copies.
- Invalid dates were not corrected because their intended dates could not be established.
- Missing unit prices were not imputed because no reliable replacement values were provided.
- The project uses a synthetic practice dataset and local files only.

## 9. Reproducibility
Keep the original input file in `data/raw/`. Open a terminal in the project root and run the commands listed in Section 3. The cleaning and validation scripts regenerate and check the processed outputs.
