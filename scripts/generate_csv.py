#!/usr/bin/env python3
"""Generate entries.csv from entries.json. Arrays are pipe-delimited."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "entries.json"
DST = ROOT / "data" / "entries.csv"

COLUMNS = [
    "id", "name", "url", "github_url", "description", "maintainer",
    "category", "subcategory", "school_of_thought", "type",
    "license", "year_introduced", "current_version", "status",
    "stars_approx", "tags", "key_concepts", "related_entries",
    "editorial_notes", "added_date",
]


def main() -> None:
    entries = json.loads(SRC.read_text())
    with DST.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=COLUMNS)
        writer.writeheader()
        for entry in entries:
            row = {}
            for col in COLUMNS:
                val = entry.get(col)
                if isinstance(val, list):
                    row[col] = " | ".join(val)
                elif val is None:
                    row[col] = ""
                else:
                    row[col] = val
            writer.writerow(row)
    print(f"Wrote {len(entries)} entries to {DST.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
