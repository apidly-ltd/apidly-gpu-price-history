#!/usr/bin/env python3
"""Schema check for data/price-history.csv: prints "OK: <n> rows" or exits 1 with the first problem."""
import csv
import datetime
import sys
from pathlib import Path

PATH = Path(__file__).resolve().parent.parent / "data" / "price-history.csv"
COLUMNS = ["day", "gpu_family", "gpu_model", "gpu_count", "min_price_per_hour_usd"]


def main() -> int:
    with PATH.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != COLUMNS:
            print(f"bad header: {reader.fieldnames}")
            return 1
        seen = set()
        n = 0
        for n, row in enumerate(reader, start=1):
            datetime.date.fromisoformat(row["day"])
            if float(row["min_price_per_hour_usd"]) <= 0 or int(row["gpu_count"]) < 1:
                print(f"row {n}: out of range: {row}")
                return 1
            key = (row["day"], row["gpu_family"], row["gpu_count"])
            if key in seen:
                print(f"row {n}: duplicate {key}")
                return 1
            seen.add(key)
    print(f"OK: {n} rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
