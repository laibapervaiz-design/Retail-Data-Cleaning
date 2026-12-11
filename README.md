# Retail Data Cleaning Project

## 1. Project Overview

This project focuses on inspecting, cleaning, and validating simulated retail transaction records using Python.

The main objectives are to:
- Identify duplicate order records.
- Detect invalid dates.
- Identify missing unit prices.
- Standardize inconsistent category formatting.
- Produce a clean transaction dataset.
- Document data quality issues and validation results.

**Dataset Notice:** This project uses synthetic data containing fictional practice transaction records. No real customer or confidential information is included.

## 2. Input Data

- **Input file:** `data/raw/retail-sales-raw.csv`
- **Original records:** 525
- **Total columns:** 8

### Data Columns

| Column | Description |
|---|---|
| order_id | Synthetic transaction identifier |
| date | Transaction date |
| region | Sales region |
| category | Product category |
| quantity | Quantity sold |
| unit_price | Selling price per unit |
| unit_cost | Cost per unit |
| returned | Return indicator (0/1) |

## 3. Tools and Setup

### Tools Used
- Python 3
- Python standard libraries:
  - `csv`
  - `datetime`
  - `collections`

No external Python packages are required.

### Project Structure

```text
Retail-Data-Cleaning/
│
├── data/
│   ├── raw/
│   │   └── retail-sales-raw.csv
│   │
│   └── processed/
│       ├── retail-sales-clean.csv
│       └── retail-sales-exceptions.csv
│
├── scripts/
│   ├── inspect_data.py
│   ├── quality_check.py
│   ├── investigate_issues.py
│   ├── clean_data.py
│   └── validate_data.py
│
├── reports/
│   ├── quality_log.csv
│   └── validation_results.csv
│
└── README.md
```

### How to Run the Project

1. Install Python 3.
2. Download or clone this repository.
3. Open a terminal in the project root directory.
4. Run the following commands in order:

```powershell
python scripts/inspect_data.py
python scripts/quality_check.py
python scripts/investigate_issues.py
python scripts/clean_data.py
python scripts/validate_data.py
```

## 4. Data Inspection and Cleaning Process

The following data quality checks and cleaning operations were performed:

### Duplicate Records
- Inspected repeated order IDs.
- Identified 25 exact duplicate rows.
- Checked repeated order IDs for conflicting records.
- No conflicting records were found.
- Removed duplicate copies while retaining one copy of each unique record.

### Invalid Dates
- Inspected transaction date values.
- Identified invalid date entries.
- Moved records with invalid dates into a separate exceptions file.
- Did not guess or replace unknown dates.

### Missing Unit Prices
- Identified records with missing `unit_price` values.
- Preserved missing values as blank.
- Did not insert estimated or zero prices.

### Category Standardization
- Removed unnecessary leading and trailing spaces.
- Standardized category capitalization.
- Final categories:
  - Accessories
  - Electronics
  - Home
  - Office

The original raw input file was preserved.

## 5. Cleaning Results

| Metric | Result |
|---|---:|
| Original records | 525 |
| Exact duplicate copies removed | 25 |
| Unique records after deduplication | 500 |
| Clean records | 490 |
| Invalid-date exceptions | 10 |
| Missing unit prices in clean file | 7 |

## 6. Output Files

| File | Description |
|---|---|
| `data/processed/retail-sales-clean.csv` | Final cleaned transaction records |
| `data/processed/retail-sales-exceptions.csv` | Records containing invalid dates |
| `reports/quality_log.csv` | Data quality issues, actions taken, and results |
| `reports/validation_results.csv` | Validation test cases and their results |

## 7. Validation and Testing

Four validation tests were executed to verify the cleaning results.

| Test Case | Expected Result | Observed Result | Status |
|---|---:|---:|---|
| Clean record count | 490 | 490 | PASS |
| Invalid dates in clean file | 0 | 0 | PASS |
| Invalid-date exceptions | 10 | 10 | PASS |
| Standardized categories | Accessories, Electronics, Home, Office | Accessories, Electronics, Home, Office | PASS |

**Validation Summary:** All four validation tests passed.

Detailed validation results, including expected results, observed results, status, and evidence references, are available in `reports/validation_results.csv`.

## 8. Assumptions and Limitations

### Assumptions
- Exact duplicate rows were treated as duplicate copies.
- Repeated order IDs were investigated for conflicting records.
- Valid dates were expected in ISO format (`YYYY-MM-DD`).
- Blank unit prices were treated as missing values.
- The dataset contains synthetic practice records.

### Limitations
- Invalid dates were not corrected because their intended values could not be established.
- Missing unit prices were not imputed because no reliable replacement values were available.
- The project uses local CSV files and Python standard libraries only.
- No external database or live sales system was used.

## 9. Reproducibility

To reproduce the results:

1. Keep the original input file in `data/raw/`.
2. Ensure Python 3 is installed.
3. Open a terminal in the project root directory.
4. Execute the inspection, quality check, investigation, cleaning, and validation scripts in the order listed in Section 3.
5. Review the generated files in `data/processed/` and `reports/`.

The cleaning script regenerates the cleaned transaction file and exceptions file. The validation script checks the output results.

## 10. Project Conclusion

The retail transaction dataset was inspected, cleaned, and validated successfully.

A total of 525 original records were processed. After removing exact duplicate copies, 500 unique records remained. Of these, 490 records were retained in the cleaned dataset, while 10 records containing invalid dates were preserved separately as exceptions.

All four validation tests passed, and the quality log documents the identified issues and actions taken.
