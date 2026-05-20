"""Add duration_minutes and weekday feature columns."""

import csv
import sys
from datetime import datetime
from pathlib import Path

IN_PATH = Path("data/transformed/events.csv")
OUT_PATH = Path("data/features/events.csv")

WEEKDAY_NAMES = (
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday",
)


def main() -> None:
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    with IN_PATH.open(newline="", encoding="utf-8") as infile, OUT_PATH.open(
        "w", newline="", encoding="utf-8"
    ) as outfile:
        reader = csv.DictReader(infile)
        fieldnames = list(reader.fieldnames or [])
        out_fields = fieldnames + ["duration_minutes", "weekday"]
        writer = csv.DictWriter(outfile, fieldnames=out_fields)
        writer.writeheader()

        count = 0
        for row in reader:
            duration_seconds = float(row["duration_seconds"])
            date_value = datetime.strptime(row["date"], "%Y-%m-%d")
            row["duration_minutes"] = str(duration_seconds / 60)
            row["weekday"] = WEEKDAY_NAMES[date_value.weekday()]
            writer.writerow({name: row[name] for name in out_fields})
            count += 1

    print(f"Wrote {count} rows to {OUT_PATH}")


if __name__ == "__main__":
    main()
