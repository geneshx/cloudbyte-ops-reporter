# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

CloudByte Ops Reporter: a single-file Python CLI (`cloudbyte_report.py`) that summarises a day of CloudByte's access log for the operations team. It is a bootcamp project built up one feature per course section, so the module comment at the top describes the current section's state.

## Commands

```
python3 cloudbyte_report.py                           # defaults: cloudbyte_access.log + users.csv
python3 cloudbyte_report.py bad.log -v                # other log, INFO messages on stderr
python3 cloudbyte_report.py --roster users.csv --user alice
python3 cloudbyte_report.py > report.txt 2> run.err   # report and log messages go to separate files
```

- Standard library only (`requirements.txt` is intentionally empty). Requires Python 3.12+: the f-strings reuse double quotes inside `{}` (e.g. `f"{records[0]["date"]}"`).
- No test suite or linter. To check a change, diff the stdout of a run against an earlier report (e.g. `baseline-report.txt`), the same way the deploy notes compare the laptop and host reports.

## Architecture

- **Input formats**
  - Access log: one event per line, five fields, parsed by the `LOG_LINE` regex into a dict with `date`, `time`, `user`, `action`, `path`, `status`:
    `2026-06-15T08:42:13 alice login "/auth/login" 200`
  - Roster `users.csv`: `username,department` columns, loaded into a `{username: department}` dict.
- **Ranking pipeline:** every report section goes through `count_and_rank(records, get_key)`, which returns `(count, key)` pairs sorted by `by_count_then_name` (busiest first, ties A→Z). Department views pass those per-user pairs to `total_and_rank(pairs, dept_of)`. Filtered views (logins, `--user`, failures where `status != "200"`) filter the records with list comprehensions first, then rank them. To add a report, write a `get_*` key function and reuse these helpers.
- **stdout vs stderr:** the report is printed to stdout. Diagnostics use the `cloudbyte_report` logger, which writes to stderr, so a redirected report stays clean. Malformed log lines are skipped with a WARNING, not raised. Keep this split: the scheduled run on the host depends on it, and the first line of stdout must be `CloudByte Access Report`.
- The triple-quoted string blocks in the file are earlier versions of the code from previous sections, kept for reference. They are not docstrings and do not run.

## Deployment

The reporter runs unattended on an AWS EC2 host (`/home/ec2-user/ops`) through a cronie/crond crontab every working day at 07:00 Berlin time. stdout goes to `/home/ec2-user/report.txt` and stderr to `/home/ec2-user/cron-report.err`, and each run overwrites both files. See `docs/deploy-notes.md` for the verification checklist. SSH keys (`*.pem`) are gitignored, and `.claude/settings.json` blocks reads of them.
