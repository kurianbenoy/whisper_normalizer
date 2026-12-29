---
name: progress-log
description: Use when the user asks to generate, update or backfill docs/PROGRESS.md, to log progress, or to know how much effort maintaining this project takes. Builds a day-by-day log and an effort summary from git history.
---

# Progress log

`docs/PROGRESS.md` has two parts: an effort summary computed by
`scripts/effort.py`, and a day-by-day log that you write from git history.

Run commands from the repository root. The only requirements are `git` and
Python 3; `gh` is optional. Without it the summary has no issue or PR columns,
so say so in the report.

## Workflow

1. **Fetch** with `git fetch --all --prune` so merged PRs are counted.
2. **Find the gap.** Read the last `### Day N` heading in `docs/PROGRESS.md`.
3. **List the days** with
   `python3 .agents/skills/progress-log/scripts/effort.py days --since YYYY-MM-DD`,
   starting from the last logged date (omit `--since` for a new log). Use its
   headings and day numbers as printed. A day is a date with a commit; dates
   are author dates.
4. **Write the entries.** For each day, read enough of `git show --stat <sha>`
   (and the diff, `CHANGELOG.md`, or `gh issue view` / `gh pr view`) to say what
   changed for a user or maintainer. Commit subjects such as `update` or
   `release` are not enough on their own.
   - One bullet per change, not per commit: a **bold lead-in sentence**, then
     `backticked` names, hashes and issue or PR numbers.
   - Name outside contributors. Mark work that is `[not on main]`.
   - Claim only what the history shows. Do not invent motives or test results.
   - If the last logged date has new commits, add bullets to that day.
5. **Refresh the summary** with
   `python3 .agents/skills/progress-log/scripts/effort.py write docs/PROGRESS.md`.
6. **Check** that the log's `### Day` headings match the `days` output. A late
   branch can add an earlier date; renumber the later headings if so.
7. **Report** the days added and the last-12-months effort line. Do not commit
   unless asked.

## New file

Start with this, then run steps 3 to 5:

```markdown
# Progress log

A day-by-day record of how whisper_normalizer is built and maintained,
reconstructed from the git history. Dates are commit dates; missing days are
days without commits.

<!-- effort:start -->
<!-- effort:end -->

## Day-by-day log
```
