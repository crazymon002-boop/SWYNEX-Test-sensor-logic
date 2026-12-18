# SWYNEX Task 3 — Test Sensor Logic

## Project overview
This project validates the supplied synthetic sensor-monitor dataset and tests missing and out-of-range input conditions. It is a local Python simulation; it does not connect to physical hardware or production systems.

## Files
- `firmware_sensor_tester.py` — runnable validation and firmware-state simulation.
- `practice-data.csv` — supplied 24-record input dataset.
- `original_input.csv` — preserved copy of the supplied input.
- `data-dictionary.csv` — supplied field definitions.
- `validation-template.csv` — original blank test template.
- `validation-template-completed.csv` — completed template with expected/observed results.
- `working_output.csv` — per-record validation and NORMAL/ALERT output.
- `test_results.csv` — three summarized test cases.
- `validation_evidence.txt` — evidence, observed outcomes and limitations.
- `execution_log.txt` — actual run summary.
- `assumptions_decisions.md` — assumptions and decisions.

## Requirements
- Python 3.9 or later recommended.
- No third-party packages required.

## Run
Open this folder in VS Code, open Terminal, and run:

```bash
python firmware_sensor_tester.py
```

To test another CSV file with the same required columns:

```bash
python firmware_sensor_tester.py path/to/input.csv
```

The script creates/overwrites `working_output.csv` and `execution_log.txt` in the current working directory.

## Actual execution summary
Input file: practice-data.csv
Records read: 24
Valid records: 24
Invalid records: 0
ALERT records among valid samples: 13
Rule: ALERT when value > threshold; otherwise NORMAL.
Note: no sensor-specific physical maximums are supplied.

## Validation
Three test cases are documented in `test_results.csv` and `validation-template-completed.csv`: normal supplied data, missing/empty input, and a negative out-of-range value. The synthetic negative/missing cases are used only for testing; the supplied original file remains unchanged.

## Reproducibility
Run the command above from this folder. Review the generated output and compare it with the committed test evidence. All data is fictional practice data.
