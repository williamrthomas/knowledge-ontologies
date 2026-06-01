#!/usr/bin/env python3
"""Refresh GitHub statistics for entries with a github_url.

Updates each entry with: stars_count, forks_count, last_commit_date,
open_issues_count, is_archived, watchers_count, created_year.

Auth: set GITHUB_TOKEN (a personal access token with public_repo scope) for
higher rate limits. Without a token you'll get 60 requests/hour, which is
not enough to refresh the full catalog.
"""
from __future__ import annotations

import json
import os
import re
import sys
import time
from datetime import datetime
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "entries.json"

GH_REPO_RE = re.compile(r"github\.com/([^/]+)/([^/#?]+)")


def parse_repo(url: str | None) -> tuple[str, str] | None:
    if not url:
        return None
    m = GH_REPO_RE.search(url)
    if not m:
        return None
    owner, repo = m.group(1), m.group(2)
    repo = repo.rstrip("/").removesuffix(".git")
    return owner, repo


def gh_get(path: str) -> dict | None:
    url = f"https://api.github.com{path}"
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "knowledge-ontologies-refresh"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = Request(url, headers=headers)
    try:
        with urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except HTTPError as exc:
        sys.stderr.write(f"  ! {url} -> HTTP {exc.code}\n")
        return None
    except Exception as exc:  # noqa: BLE001
        sys.stderr.write(f"  ! {url} -> {exc}\n")
        return None


def humanize_stars(n: int) -> str:
    if n >= 1000:
        return f"{n/1000:.1f}k".rstrip("0").rstrip(".") + "k" if False else (
            f"{round(n/1000)}k" if n >= 10_000 else f"{n/1000:.1f}k"
        )
    return str(n)


def main() -> None:
    entries = json.loads(SRC.read_text())
    updated = 0
    for entry in entries:
        parsed = parse_repo(entry.get("github_url"))
        if not parsed:
            continue
        owner, repo = parsed
        sys.stderr.write(f"  - {owner}/{repo}\n")
        data = gh_get(f"/repos/{owner}/{repo}")
        if not data:
            continue
        entry["stars_count"] = data.get("stargazers_count")
        entry["forks_count"] = data.get("forks_count")
        entry["open_issues_count"] = data.get("open_issues_count")
        entry["is_archived"] = data.get("archived", False)
        entry["watchers_count"] = data.get("subscribers_count")
        pushed = data.get("pushed_at")
        if pushed:
            entry["last_commit_date"] = pushed[:10]
        created = data.get("created_at")
        if created:
            entry["created_year"] = int(created[:4])
        if data.get("stargazers_count") is not None:
            entry["stars_approx"] = humanize_stars(int(data["stargazers_count"]))
        updated += 1
        time.sleep(0.25)
    SRC.write_text(json.dumps(entries, indent=2) + "\n")
    sys.stderr.write(f"\nRefreshed {updated} entries with GitHub stats.\n")


if __name__ == "__main__":
    main()
