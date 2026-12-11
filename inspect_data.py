
import csv
from pathlib import Path

# Dataset ka path
file_path = Path("data/raw/retail-sales-raw.csv")

# Check whether file exists
if not file_path.exists():
    print("Error: CSV file not found!")
else:
    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        print("Column Names:")
        print(reader.fieldnames)

        rows = list(reader)

        print("\nTotal Records:", len(rows))

        print("\nFirst 5 Records:")
        for row in rows[:5]:
            print(row)
