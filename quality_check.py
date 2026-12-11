
import csv
from pathlib import Path
from collections import Counter
from datetime import datetime

file_path = Path("data/raw/retail-sales-raw.csv")

with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    rows = list(reader)

print("DATA QUALITY REPORT")
print("=" * 35)

# 1. Missing values
print("\n1. Missing Values")

for column in reader.fieldnames:
    missing = sum(
        1 for row in rows
        if not row[column].strip()
    )
    print(f"{column}: {missing}")

# 2. Exact duplicate rows
print("\n2. Exact Duplicate Rows")

row_counts = Counter(
    tuple(row[column] for column in reader.fieldnames)
    for row in rows
)

duplicates = sum(count - 1 for count in row_counts.values())
print("Duplicate records:", duplicates)

# 3. Invalid dates
print("\n3. Invalid Dates")

invalid_dates = 0

for row in rows:
    try:
        datetime.strptime(row["date"].strip(), "%Y-%m-%d")
    except ValueError:
        invalid_dates += 1

print("Invalid dates:", invalid_dates)

# 4. Category formatting
print("\n4. Category Formatting")

for category in sorted(set(row["category"] for row in rows)):
    if category != category.strip():
        print("Extra spaces found:", repr(category))

# 5. Returned values
print("\n5. Returned Values")

invalid_returns = sum(
    1 for row in rows
    if row["returned"].strip() not in ("0", "1")
)

print("Invalid returned values:", invalid_returns)
