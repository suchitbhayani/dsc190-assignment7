"""Add a date column derived from the normalized timestamp."""

import csv
import sys
from pathlib import Path

IN_PATH = Path("data/clean/events.csv")
OUT_PATH = Path("data/transformed/events.csv")


def main() -> None:
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    with IN_PATH.open(newline="", encoding="utf-8") as infile, OUT_PATH.open(
        "w", newline="", encoding="utf-8"
    ) as outfile:
        reader = csv.DictReader(infile)
        fieldnames = list(reader.fieldnames or [])
        if "date" in fieldnames:
            print("date column already present", file=sys.stderr)
            sys.exit(1)

        out_fields = fieldnames + ["date"]
        writer = csv.DictWriter(outfile, fieldnames=out_fields)
        writer.writeheader()

        for row in reader:
            row["date"] = row["timestamp"][:10]
            writer.writerow({name: row[name] for name in out_fields})

    print(f"Wrote transformed data to {OUT_PATH}")


if __name__ == "__main__":
    main()
