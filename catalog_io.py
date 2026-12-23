"""Read CSV, JSON and optionally XLSX catalogs."""
import csv
import json
from pathlib import Path

def load_catalog(path):
    path = Path(path)
    if path.suffix.lower() == ".csv":
        with path.open(encoding="utf-8-sig", newline="") as f:
            return list(csv.DictReader(f))
    if path.suffix.lower() == ".json":
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, list) or not all(isinstance(r, dict) for r in data):
            raise ValueError("Expected an array of objects")
        return data
    if path.suffix.lower() == ".xlsx":
        from openpyxl import load_workbook
        book = load_workbook(path, read_only=True, data_only=True)
        try:
            rows = iter(book.active.values)
            headers = next(rows, ())
            return [dict(zip(headers, row)) for row in rows]
        finally:
            book.close()
    raise ValueError("Unsupported format")

def clean_catalog(rows):
    return [{str(k).strip().lower(): str(v).strip() if v is not None else "" for k, v in row.items()} for row in rows]

def save_json(rows, path):
    Path(path).write_text(json.dumps(rows, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
