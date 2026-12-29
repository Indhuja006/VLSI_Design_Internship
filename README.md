# VLSI Design Internship - Task 02: Write Verilog

## 1. Project purpose
Implement a small synthesizable combinational logic module using the supplied fictional practice data.

## 2. Input files
- `input/practice-data.csv`: the original 16-row, six-field practice dataset.
- `input/data-dictionary.csv`: the supplied field descriptions.
- `validation/validation-template.csv`: the supplied validation format.

The original input files are preserved unchanged. Additional validation CSVs are synthetic examples and are clearly labeled by their filenames.

## 3. Logic inferred from the supplied data
The only row with `expected_output=1` is T08: `reset=0, enable=1, input_a=1, input_b=1`. All other 15 supplied rows have output 0.

The Boolean expression matching all 16 supplied records is:

```verilog
expected_output = (~reset) & enable & input_a & input_b;
```

This expression is inferred from the supplied truth-table data.

## 4. Verilog source
`source/digital_controller.v` contains the synthesizable combinational module. The module accepts four one-bit inputs and produces one output. It does not read or parse CSV files.

## 5. Verilog simulation
`testbench/digital_controller_tb.v` checks all 16 supplied records and includes two simulation-only unknown (`X`) value diagnostics. An `X` is a simulator's unknown state, not a normal physical binary input and not a defined CSV missing-value policy.

Run from the project root with Icarus Verilog:

```bash
mkdir -p results
iverilog -g2012 -o results/controller_sim source/digital_controller.v testbench/digital_controller_tb.v
vvp results/controller_sim | tee results/simulation_log.txt
```

The project owner previously reported that all 16 supplied-data testbench cases passed using Icarus Verilog 12.0. Re-run the commands above on the submission machine and include the generated `results/simulation_log.txt` as reproducible evidence. The CSV validation log in this package is separate from the Verilog simulator log.

## 6. CSV validation policy and test results
The project guide asks for a normal case, an empty/missing-input case, and a case violating a documented constraint. The supplied dictionary does not define missing-value handling or additional legal-value constraints. To make these checks explicit and testable at the CSV input boundary, this project documents the following preprocessing policy:

- Every required field must be present and non-empty.
- `reset`, `enable`, `input_a`, `input_b`, and `expected_output` must each be exactly `0` or `1`.
- `expected_output` must agree with the Boolean expression in Section 3.
- A CSV row failing any rule is rejected before its values are used as one-bit Verilog inputs.

`validation/validate_csv.py` implements this CSV-level policy. `validation/run_validation_tests.py` tests three synthetic cases. Run:

```bash
python3 validation/run_validation_tests.py
```

Recorded result: 3/3 CSV validation tests passed. Details are in `results/csv_validation_log.txt` and `validation/validation-results.csv`.

These three cases validate the CSV preprocessing policy. They do not mean the Verilog module itself detects blank cells or values such as `2`; those are rejected before simulation because the hardware module has one-bit ports.

## 7. Assumptions and limitations
- Normal Verilog inputs are one-bit binary signals.
- `reset` is active-high and forces output low, consistent with the supplied rows.
- The module is combinational; it has no clock or stored state.
- The CSV validator is a separate Python preprocessing utility, not synthesizable hardware.
- The practice dataset is fictional/synthetic; do not use real personal or confidential data.

## 8. Reproducibility and submission contents
Keep the original CSVs, Verilog source, testbench, Python CSV validator, synthetic test fixtures, validation results, and both logs together. Include a fresh Verilog simulation log from the machine used for submission. Document the simulator and version used.
