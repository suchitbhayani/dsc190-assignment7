"""Clean raw events: drop invalid rows and normalize timestamps."""

import csv
import sys
from datetime import datetime
from pathlib import Path

RAW_PATH = Path("data/raw/events.csv")
OUT_PATH = Path("data/clean/events.csv")

VALID_EVENT_TYPES = frozenset({"click", "login", "purchase", "scroll", "view"})

TIMESTAMP_FORMATS = (
    "%Y-%m-%d %H:%M:%S",
    "%m/%d/%Y %H:%M:%S",
    "%Y-%m-%dT%H:%M:%S",
    "%Y-%m-%dT%H:%M:%S.%f",
)


def parse_timestamp(value: str) -> datetime | None:
    value = value.strip()
    for fmt in TIMESTAMP_FORMATS:
        try:
            return datetime.strptime(value, fmt)
        except ValueError:
            continue
    return None


def is_missing(value: str | None) -> bool:
    return value is None or not str(value).strip()


def main() -> None:
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    kept = 0
    with RAW_PATH.open(newline="", encoding="utf-8") as infile, OUT_PATH.open(
        "w", newline="", encoding="utf-8"
    ) as outfile:
        reader = csv.DictReader(infile)
        fieldnames = reader.fieldnames
        if fieldnames is None:
            print("Missing CSV header", file=sys.stderr)
            sys.exit(1)

        writer = csv.DictWriter(outfile, fieldnames=fieldnames)
        writer.writeheader()

        for row in reader:
            if any(is_missing(row.get(col)) for col in fieldnames):
                continue

            event_type = row["event_type"].strip()
            if event_type not in VALID_EVENT_TYPES:
                continue

            duration_str = row["duration_seconds"].strip()
            try:
                duration = float(duration_str)
            except ValueError:
                continue
            if duration <= 0:
                continue

            parsed = parse_timestamp(row["timestamp"])
            if parsed is None:
                continue

            writer.writerow(
                {
                    "user_id": row["user_id"].strip(),
                    "timestamp": parsed.strftime("%Y-%m-%dT%H:%M:%S"),
                    "event_type": event_type,
                    "duration_seconds": duration_str,
                }
            )
            kept += 1

    print(f"Wrote {kept} rows to {OUT_PATH}")


if __name__ == "__main__":
    main()
