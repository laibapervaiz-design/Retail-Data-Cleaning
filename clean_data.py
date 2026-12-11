import csv
from datetime import datetime

input_file = "data/raw/retail-sales-raw.csv"
output_file = "data/processed/retail-sales-clean.csv"
exceptions_file = "data/processed/retail-sales-exceptions.csv"

with open(input_file, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    rows = list(reader)

# Remove exact duplicate rows
unique_rows = []
seen = set()

for row in rows:
    row_key = tuple(sorted(row.items()))

    if row_key not in seen:
        seen.add(row_key)
        unique_rows.append(row)

# Separate valid and invalid dates
clean_rows = []
exception_rows = []

for row in unique_rows:
    row["category"] = row["category"].strip().title()

    try:
        datetime.strptime(row["date"].strip(), "%Y-%m-%d")
        clean_rows.append(row)
    except ValueError:
        exception_rows.append(row)

# Save clean records
with open(output_file, "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(clean_rows)

# Save invalid-date records separately
with open(exceptions_file, "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(exception_rows)

print("CLEANING SUMMARY")
print("=" * 30)
print("Original records:", len(rows))
print("After duplicate removal:", len(unique_rows))
print("Clean records:", len(clean_rows))
print("Invalid-date exceptions:", len(exception_rows))