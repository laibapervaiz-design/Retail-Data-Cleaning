import csv
from collections import Counter

clean_file = "data/processed/retail-sales-clean.csv"
exceptions_file = "data/processed/retail-sales-exceptions.csv"

with open(clean_file, "r", encoding="utf-8", newline="") as file:
    clean_rows = list(csv.DictReader(file))

with open(exceptions_file, "r", encoding="utf-8", newline="") as file:
    exception_rows = list(csv.DictReader(file))

tests = []

# Test 1: Expected clean record count
tests.append({
    "test": "Clean record count",
    "expected": 490,
    "observed": len(clean_rows)
})

# Test 2: No invalid dates in clean file
invalid_dates = [
    row for row in clean_rows
    if row["date"].strip() == "invalid-date"
]

tests.append({
    "test": "Invalid dates in clean file",
    "expected": 0,
    "observed": len(invalid_dates)
})

# Test 3: Invalid dates are preserved in exceptions
tests.append({
    "test": "Invalid-date exceptions",
    "expected": 10,
    "observed": len(exception_rows)
})

# Test 4: Categories are standardized
expected_categories = {"Accessories", "Electronics", "Home", "Office"}
observed_categories = set(row["category"] for row in clean_rows)

tests.append({
    "test": "Standardized categories",
    "expected": sorted(expected_categories),
    "observed": sorted(observed_categories)
})

# Display results
print("VALIDATION RESULTS")
print("=" * 50)

for test in tests:
    passed = test["expected"] == test["observed"]

    print("\nTest:", test["test"])
    print("Expected:", test["expected"])
    print("Observed:", test["observed"])
    print("Status:", "PASS" if passed else "FAIL")