"""Validate a CSV product catalog using Python's standard library."""
import argparse
import csv
import json
from decimal import Decimal, InvalidOperation

def validate(rows):
    issues = []
    seen = set()
    for line, row in enumerate(rows, 2):
        sku = (row.get("sku") or "").strip()
        def report(field, message):
            issues.append({"line": line, "field": field, "message": message})
        if not sku:
            report("sku", "Missing SKU")
        elif sku in seen:
            report("sku", "Duplicate SKU")
        if sku:
            seen.add(sku)
        if not (row.get("name") or "").strip():
            report("name", "Missing product name")
        for field in ("price", "stock"):
            try:
                value = Decimal((row.get(field) or "").strip())
                if not value.is_finite() or value < 0 or (field == "stock" and value != value.to_integral_value()):
                    raise ValueError()
            except (InvalidOperation, ValueError):
                report(field, "Invalid nonnegative " + ("integer" if field == "stock" else "number"))
    return issues

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    args = parser.parse_args()
    try:
        with open(args.csv_file, encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            missing = {"sku", "name", "price", "stock"} - set(reader.fieldnames or [])
            if missing:
                parser.error("Missing columns: " + ", ".join(sorted(missing)))
            issues = validate(reader)
    except (OSError, UnicodeError, csv.Error) as exc:
        parser.error(str(exc))
    print(json.dumps(issues, indent=2))
    return int(bool(issues))

if __name__ == "__main__":
    raise SystemExit(main())
