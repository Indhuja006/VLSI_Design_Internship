#!/usr/bin/env python3
"""Run the three documented CSV-level validation cases."""
from pathlib import Path
from validate_csv import validate_csv

ROOT = Path(__file__).resolve().parent
CASES = [
    ("T01", "Normal binary input", "T01_normal.csv", True),
    ("T02", "Missing/empty input_a", "T02_missing.csv", False),
    ("T03", "Constraint violation: input_a=2", "T03_constraint_violation.csv", False),
]

failures = 0
print("TEST, DESCRIPTION, EXPECTED, OBSERVED, RESULT")
for test_id, description, filename, should_accept in CASES:
    errors = validate_csv(ROOT / "test_inputs" / filename)
    accepted = not errors
    expected = "ACCEPTED" if should_accept else "REJECTED"
    observed = "ACCEPTED" if accepted else "REJECTED"
    passed = accepted == should_accept
    print(f"{test_id}, {description}, {expected}, {observed}, {'PASS' if passed else 'FAIL'}")
    if errors:
        for error in errors:
            print(f"  detail: {error}")
    failures += not passed
print(f"SUMMARY: {len(CASES)-failures}/{len(CASES)} CSV validation tests passed.")
raise SystemExit(1 if failures else 0)
