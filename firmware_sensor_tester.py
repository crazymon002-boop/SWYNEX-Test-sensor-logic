"""
SWYNEX Task 3 - Test Sensor Logic
Run: python firmware_sensor_tester.py
Optional: python firmware_sensor_tester.py practice-data.csv
Only Python standard-library modules are required.
"""
from pathlib import Path
from datetime import datetime
import csv
import sys

REQUIRED = ["sample_id", "timestamp", "sensor", "value", "threshold", "status"]
SENSORS = {"voltage", "current", "temperature"}
STATUSES = {"open", "pending", "closed"}

def validate_row(row, line_number):
    errors = []
    for field in REQUIRED:
        if field not in row or str(row[field]).strip() == "":
            errors.append(f"Line {line_number}: missing/empty field '{field}'")
    if errors:
        return errors

    if row["sensor"].strip().lower() not in SENSORS:
        errors.append(f"Line {line_number}: unsupported sensor '{row['sensor']}'")
    if row["status"].strip().lower() not in STATUSES:
        errors.append(f"Line {line_number}: invalid status '{row['status']}'")

    try:
        datetime.fromisoformat(row["timestamp"].strip().replace("Z", "+00:00"))
    except ValueError:
        errors.append(f"Line {line_number}: invalid ISO-8601 timestamp")

    try:
        value = float(row["value"])
        threshold = float(row["threshold"])
        if value < 0:
            errors.append(f"Line {line_number}: sensor value is below allowed minimum 0")
        if threshold < 0:
            errors.append(f"Line {line_number}: threshold is below allowed minimum 0")
    except ValueError:
        errors.append(f"Line {line_number}: value and threshold must be numeric")
    return errors

def read_rows(path):
    with path.open("r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        if not reader.fieldnames:
            return [], ["Input file has no header or records"]
        missing_headers = [f for f in REQUIRED if f not in reader.fieldnames]
        if missing_headers:
            return [], [f"Missing required columns: {', '.join(missing_headers)}"]
        return list(reader), []

def firmware_state(row):
    return "ALERT" if float(row["value"]) > float(row["threshold"]) else "NORMAL"

def write_csv(path, rows, fieldnames):
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

def main():
    input_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("practice-data.csv")
    if not input_path.exists():
        raise SystemExit(f"Input file not found: {input_path}")

    rows, file_errors = read_rows(input_path)
    output_rows = []
    invalid_rows = 0
    alerts = 0
    log = [f"Input file: {input_path}", f"Records read: {len(rows)}"]

    if file_errors:
        log.extend(file_errors)
    elif not rows:
        log.append("ERROR: input contains zero samples")
    else:
        for index, row in enumerate(rows, start=2):
            errors = validate_row(row, index)
            result = dict(row)
            result["validation_result"] = "FAIL" if errors else "PASS"
            result["validation_errors"] = " | ".join(errors)
            if errors:
                invalid_rows += 1
                result["firmware_state"] = "NOT_PROCESSED"
            else:
                result["firmware_state"] = firmware_state(row)
                if result["firmware_state"] == "ALERT":
                    alerts += 1
            output_rows.append(result)

    fields = REQUIRED + ["validation_result", "validation_errors", "firmware_state"]
    write_csv(Path("working_output.csv"), output_rows, fields)
    log += [
        f"Valid records: {len(rows) - invalid_rows if not file_errors else 0}",
        f"Invalid records: {invalid_rows}",
        f"ALERT records among valid samples: {alerts}",
        "Rule: ALERT when value > threshold; otherwise NORMAL.",
        "Note: no sensor-specific physical maximums are supplied."
    ]
    Path("execution_log.txt").write_text("\n".join(log) + "\n", encoding="utf-8")
    print("\n".join(log))

if __name__ == "__main__":
    main()
