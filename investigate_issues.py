
import csv
from collections import Counter, defaultdict

file_path = "data/raw/retail-sales-raw.csv"

with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    rows = list(reader)

# Count order IDs
order_counts = Counter(row["order_id"] for row in rows)

print("REPEATED ORDER IDs")
print("=" * 35)

for order_id, count in order_counts.items():
    if count > 1:
        print(order_id, "appears", count, "times")

# Inspect repeated IDs with different records
print("\nREPEATED IDs WITH DIFFERENT RECORDS")
print("=" * 35)

grouped = defaultdict(list)

for row in rows:
    grouped[row["order_id"]].append(row)

for order_id, records in grouped.items():
    if len(records) > 1:
        unique_records = {
            tuple(sorted(record.items()))
            for record in records
        }

        if len(unique_records) > 1:
            print("\nOrder ID:", order_id)
            for record in records:
                print(record)
# Verify duplicate removal
unique_rows = {
    tuple(sorted(row.items()))
    for row in rows
}

print("\nDUPLICATE REMOVAL SUMMARY")
print("=" * 35)
print("Original records:", len(rows))
print("Unique records:", len(unique_rows))
print("Duplicate copies:", len(rows) - len(unique_rows))