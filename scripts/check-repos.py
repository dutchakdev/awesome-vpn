#!/usr/bin/env python3
"""Report archived, missing, renamed and stale GitHub projects linked from README.md.

Usage:
    GITHUB_TOKEN=... python3 scripts/check-repos.py [README.md] [--stale-days 365] [--output report.md]

Links to /tree/<branch> are checked against that branch instead of the default one.
Repositories listed in scripts/check-repos.ignore are exempt from the stale check
(use it for finished, stable projects such as official WireGuard libraries).

Exit code is 1 when at least one problem is found, so it can gate CI.
Only the Python standard library is used.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
import urllib.request

API = "https://api.github.com/graphql"
SKIP = {"dutchakdev/awesome-vpn", "vshymanskyy/StandWithUkraine"}
LINK = re.compile(r"\]\(https://github\.com/([\w.-]+)/([\w.-]+)(?:/tree/([\w.-]+))?")
IGNORE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "check-repos.ignore")
BATCH = 50


def repos_from(path: str) -> dict[str, str | None]:
    """Map owner/name to the branch named in the link (None means default branch)."""
    text = open(path, encoding="utf-8").read()
    seen: dict[str, str | None] = {}
    for owner, name, branch in LINK.findall(text):
        slug = f"{owner}/{name.removesuffix('.git')}"
        if slug not in SKIP:
            seen.setdefault(slug, None)
            if branch and seen[slug] is None:
                seen[slug] = branch
    return seen


def ignored() -> set[str]:
    if not os.path.exists(IGNORE_FILE):
        return set()
    with open(IGNORE_FILE, encoding="utf-8") as fh:
        return {line.split("#", 1)[0].strip().lower() for line in fh if line.split("#", 1)[0].strip()}


def query(token: str, slugs: list[str], branches: dict[str, str | None]) -> dict:
    commit = "target { ... on Commit { committedDate } }"
    parts = []
    for i, slug in enumerate(slugs):
        owner, name = slug.split("/", 1)
        branch = branches.get(slug)
        ref = f"ref(qualifiedName: {json.dumps(branch)})" if branch else "defaultBranchRef"
        fields = f"nameWithOwner isArchived pushedAt branch: {ref} {{ {commit} }}"
        parts.append(f"r{i}: repository(owner: {json.dumps(owner)}, name: {json.dumps(name)}) {{ {fields} }}")
    body = json.dumps({"query": "query {" + " ".join(parts) + "}"}).encode()
    req = urllib.request.Request(
        API,
        data=body,
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.load(resp).get("data") or {}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("readme", nargs="?", default="README.md")
    ap.add_argument("--stale-days", type=int, default=365)
    ap.add_argument("--output", help="write a Markdown report to this file")
    args = ap.parse_args()

    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token:
        print("GITHUB_TOKEN is not set", file=sys.stderr)
        return 2

    branches = repos_from(args.readme)
    slugs = list(branches)
    exempt = ignored()
    cutoff = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=args.stale_days)
    problems: list[tuple[str, str, str]] = []

    for start in range(0, len(slugs), BATCH):
        chunk = slugs[start : start + BATCH]
        data = query(token, chunk, branches)
        for i, slug in enumerate(chunk):
            repo = data.get(f"r{i}")
            if repo is None:
                problems.append((slug, "missing", "repository not found"))
                continue
            if repo["isArchived"]:
                problems.append((slug, "archived", "repository is archived"))
                continue
            if repo["nameWithOwner"].lower() != slug.lower():
                problems.append((slug, "renamed", f"now `{repo['nameWithOwner']}`"))
            if slug.lower() in exempt:
                continue
            target = (repo.get("branch") or {}).get("target") or {}
            last = target.get("committedDate") or repo["pushedAt"]
            if last and dt.datetime.fromisoformat(last.replace("Z", "+00:00")) < cutoff:
                problems.append((slug, "stale", f"last commit {last[:10]}"))

    lines = [
        f"Checked {len(slugs)} GitHub repositories, found {len(problems)} problem(s).",
        "",
    ]
    if problems:
        lines += ["| Repository | Status | Details |", "| --- | --- | --- |"]
        lines += [f"| [{s}](https://github.com/{s}) | {k} | {d} |" for s, k, d in sorted(problems, key=lambda p: (p[1], p[0]))]
    report = "\n".join(lines) + "\n"

    print(report)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as fh:
            fh.write("## Repository health\n\n" + report)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
