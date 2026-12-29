#!/usr/bin/env python3
"""Validate the CSV interface contract before sending 1-bit values to Verilog."""
import csv
import sys
from pathlib import Path

REQUIRED = ["case_id", "reset", "enable", "input_a", "input_b", "expected_output"]
BIT_FIELDS = ["reset", "enable", "input_a", "input_b", "expected_output"]


def validate_csv(path):
    errors = []
    try:
        with Path(path).open(newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames is None:
                return ["CSV has no header row"]
            missing_columns = [name for name in REQUIRED if name not in reader.fieldnames]
            if missing_columns:
                return ["Missing required column(s): " + ", ".join(missing_columns)]
            rows = list(reader)
    except OSError as exc:
        return [f"Cannot read file: {exc}"]

    if not rows:
        return ["CSV contains no data rows"]

    for row_number, row in enumerate(rows, start=2):
        case_id = (row.get("case_id") or "").strip() or f"row {row_number}"
        for field in REQUIRED:
            if row.get(field) is None or row[field].strip() == "":
                errors.append(f"{case_id}: missing/empty field '{field}'")
        for field in BIT_FIELDS:
            value = (row.get(field) or "").strip()
            if value and value not in ("0", "1"):
                errors.append(f"{case_id}: '{field}' must be 0 or 1, got '{value}'")
        if all((row.get(field) or "").strip() in ("0", "1") for field in BIT_FIELDS):
            reset, enable, a, b, supplied = (int(row[field]) for field in BIT_FIELDS)
            calculated = (1 - reset) & enable & a & b
            if supplied != calculated:
                errors.append(
                    f"{case_id}: expected_output mismatch; CSV says {supplied}, logic gives {calculated}"
                )
    return errors


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 validation/validate_csv.py <csv-file>")
        sys.exit(2)
    problems = validate_csv(sys.argv[1])
    if problems:
        print("REJECTED")
        for problem in problems:
            print(" - " + problem)
        sys.exit(1)
    print("ACCEPTED: CSV structure and binary values are valid; expected_output matches the logic.")
