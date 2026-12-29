#!/usr/bin/env python3
"""Derive the progress log's day list and effort summary from git history.

    effort.py days [--since YYYY-MM-DD]   commits grouped into numbered days
    effort.py write docs/PROGRESS.md      replace the effort block in the log

Standard library only. `gh` is optional and adds issue and PR counts.
"""

import argparse
import json
import subprocess
from collections import Counter, defaultdict
from datetime import datetime, timedelta

MAINTAINER_EMAILS = {"kurian.bkk@gmail.com"}
AI_AUTHORS = {"Claude", "Codex", "Copilot", "opencode"}
SESSION_GAP = timedelta(hours=2)
SESSION_LEAD = timedelta(minutes=30)  # work done before a session's first commit
START, END = "<!-- effort:start -->", "<!-- effort:end -->"


def run(*cmd):
    return subprocess.run(cmd, capture_output=True, text=True, check=True).stdout


def commits():
    """Commits on main and every unmerged branch, oldest first."""
    out = run(
        "git", "log", "--exclude=gh-pages", "--branches",
        "--exclude=origin/gh-pages", "--remotes",
        "--format=%x01%h%x00%aI%x00%an%x00%ae%x00%P%x00%s", "--name-only",
    )
    main = set(run("git", "log", "--format=%h", "origin/main", "main").split())
    seen, result = set(), []
    for block in out.split("\x01")[1:]:
        head, _, files = block.partition("\n")
        sha, date, author, email, parents, subject = head.split("\x00")
        when = datetime.fromisoformat(date)
        # A rebased or cherry-picked copy keeps the author time and subject.
        key = (when, subject)
        if key in seen:
            continue
        seen.add(key)
        result.append(dict(
            sha=sha, when=when, author=author, email=email, subject=subject,
            merge=len(parents.split()) > 1, files=files.split(),
            merged=sha in main,
        ))
    return sorted(result, key=lambda c: c["when"])


def who(c):
    if c["email"] in MAINTAINER_EMAILS:
        return "maintainer"
    if "[bot]" in c["author"]:
        return "bots"
    if c["author"] in AI_AUTHORS:
        return "AI agent"
    return "contributors"


def area(c):
    subject, files = c["subject"].lower(), c["files"]
    if any(w in subject for w in ("release", "bump", "version", "changelog")):
        return "Releases"
    if any(f.startswith(("nbs/", "whisper_normalizer/", "tests/", "examples/")) for f in files):
        return "Code, notebooks and tests"
    if any(f.startswith(".github/workflows") or f in ("pyproject.toml", "settings.ini", "uv.lock", ".gitignore") for f in files):
        return "CI and packaging"
    return "Docs and repo upkeep"


def by_day(log):
    days = defaultdict(list)
    for c in log:
        days[c["when"].date()].append(c)
    return dict(sorted(days.items()))


def hours(log):
    """Rough hours from commit timestamps, per author."""
    stamps = defaultdict(list)
    for c in log:
        stamps[c["email"]].append(c["when"])
    total = timedelta()
    for times in stamps.values():
        times.sort()
        total += SESSION_LEAD
        for a, b in zip(times, times[1:]):
            total += b - a if b - a <= SESSION_GAP else SESSION_LEAD
    return total.total_seconds() / 3600


def github_counts():
    counts = {}
    try:
        for kind in ("issue", "pr"):
            items = json.loads(run("gh", kind, "list", "--state", "all",
                                   "--limit", "1000", "--json", "createdAt"))
            counts[kind] = Counter(int(i["createdAt"][:4]) for i in items)
    except (OSError, subprocess.CalledProcessError):
        return {}
    return counts


def table(header, rows):
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    lines += ["| " + " | ".join(str(v) for v in row) + " |" for row in rows]
    return "\n".join(lines)


def summary(log):
    days = by_day(log)
    work = [c for c in log if not c["merge"]]
    gh = github_counts()

    def row(label, start, end, extra=()):
        part = [c for c in work if start <= c["when"].date() <= end]
        mine = [c for c in part if who(c) == "maintainer"]
        return [label, sum(start <= d <= end for d in days), len(part), len(mine),
                len(part) - len(mine), round(hours(mine)), *extra]

    first, last = min(days), max(days)
    header = ["Period", "Active days", "Commits", "By maintainer", "By others", "Maintainer hours (est.)"]
    if gh:
        header += ["Issues opened", "PRs opened"]
    rows = []
    for year in range(first.year, last.year + 1):
        label = f"{year} (to {last:%-d %b})" if year == last.year else str(year)
        extra = (gh["issue"][year], gh["pr"][year]) if gh else ()
        rows.append(row(label, first.replace(year=year, month=1, day=1),
                        first.replace(year=year, month=12, day=31), extra))
    extra = (sum(gh["issue"].values()), sum(gh["pr"].values())) if gh else ()
    rows.append(row("**All time**", first, last, extra))

    recent_start = last - timedelta(days=364)
    recent_days = [d for d in days if d >= recent_start]
    recent = [c for c in work if c["when"].date() >= recent_start]
    recent_hours = hours([c for c in recent if who(c) == "maintainer"])
    months = Counter(f"{d:%Y-%m}" for d in recent_days)
    busiest = ", ".join(f"{datetime.strptime(m, '%Y-%m'):%b %Y} ({n})" for m, n in months.most_common(3))

    areas = Counter(area(c) for c in work)
    recent_areas = Counter(area(c) for c in recent)
    authors = Counter(who(c) for c in work)

    return "\n\n".join([
        "## Effort to maintain",
        f"Computed from git history, {first:%-d %b %Y} to {last:%-d %b %Y}. "
        "Regenerate with `.agents/skills/progress-log/scripts/effort.py`; do not edit by hand.",
        table(header, rows),
        f"**Last 12 months:** {len(recent_days)} active days, {len(recent)} commits, about "
        f"{recent_hours:.0f} maintainer hours ({recent_hours / 12:.1f} a month). "
        f"Work was bursty, on {len(months)} of the months; busiest by active days: {busiest}.",
        table(["Kind of work", "Commits, all time", "Commits, last 12 months"],
              [[a, n, recent_areas[a]] for a, n in areas.most_common()]),
        "Commits by author type: " + ", ".join(f"{k} {n}" for k, n in authors.most_common()) + ".",
        "**Reading the hours:** git records when work was committed, not how long it took. The estimate "
        f"adds the gaps of up to {SESSION_GAP.seconds // 3600} h between one author's commits, plus "
        f"{SESSION_LEAD.seconds // 60} min per session. It leaves out issue triage, PR review, research and "
        "AI-agent run time, so treat it as a floor. AI assistance also makes recent commit counts "
        "a poor guide to human time.",
    ])


def print_days(log, since):
    for number, (day, items) in enumerate(by_day(log).items(), 1):
        if since and str(day) < since:
            continue
        print(f"\n### Day {number} — {day:%a, %-d %b %Y}")
        for c in items:
            flags = ("" if who(c) == "maintainer" else f" [{c['author']}]")
            flags += " [merge]" if c["merge"] else ""
            flags += "" if c["merged"] else " [not on main]"
            print(f"{c['sha']} {c['subject']}{flags}")


def write(log, path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    before, start, rest = text.partition(START)
    _, end, after = rest.partition(END)
    if not (start and end):
        raise SystemExit(f"{path} needs the {START} and {END} markers")
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"{before}{START}\n{summary(log)}\n{END}{after}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("days").add_argument("--since")
    sub.add_parser("write").add_argument("path")
    args = parser.parse_args()
    if args.command == "days":
        print_days(commits(), args.since)
    else:
        write(commits(), args.path)
