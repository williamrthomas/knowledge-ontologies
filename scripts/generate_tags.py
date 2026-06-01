#!/usr/bin/env python3
"""Generate data/tags.json — tag taxonomy across all entries."""
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "entries.json"
DST = ROOT / "data" / "tags.json"


def main() -> None:
    entries = json.loads(SRC.read_text())
    by_tag: dict[str, list[str]] = defaultdict(list)
    for entry in entries:
        for tag in entry.get("tags", []):
            by_tag[tag].append(entry["id"])

    taxonomy = {
        "generated_from": "data/entries.json",
        "total_tags": len(by_tag),
        "tags": [
            {"tag": tag, "count": len(ids), "entry_ids": sorted(ids)}
            for tag, ids in sorted(by_tag.items(), key=lambda kv: (-len(kv[1]), kv[0]))
        ],
    }
    DST.write_text(json.dumps(taxonomy, indent=2) + "\n")
    print(f"Wrote {len(by_tag)} tags to {DST.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
