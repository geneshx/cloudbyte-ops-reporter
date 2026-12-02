#!/usr/bin/env python3
"""CloudByte Ops Reporter: summarise CloudByte's activity from the command line."""

import argparse
import csv
import logging
import re

# Section 8 worked solution for the CloudByte Ops Reporter: the Section 7 tool
# given a command line and log messages. Three values that were written in the
# source of main() now come from the command line via argparse: the log path (a
# positional with a default), the roster path (--roster), and the one user the
# per-user report is about (--user; absent means skip that report). A module
# logger sends log messages to stderr instead of print() to stdout, so the report
# stays clean when it is redirected to a file, and a malformed log line is
# skipped-and-logged instead of crashing the whole run. -v turns on the
# INFO-level log messages.

LOG_LINE = r'(?P<date>[0-9-]+)T(?P<time>[0-9:]+) (?P<user>[a-z]+) (?P<action>[a-z]+) "(?P<path>[^"]+)" (?P<status>[0-9]+)'

log = logging.getLogger("cloudbyte_report")

def build_parser():
    """Build the command-line parser for the Ops Reporter."""
    parser = argparse.ArgumentParser(
        description="Summarise CloudByte activity from the command line.",
    )
    parser.add_argument(
        "log", nargs="?", default="cloudbyte_access.log",
        help="path to the access log (default: cloudbyte_access.log)",
    )
    parser.add_argument(
        "--roster", default="users.csv",
        help="path to the staff roster CSV (default: users.csv)",
    )
    parser.add_argument(
        "--user",
        help="also print the per-action report for this one username",
    )
    parser.add_argument(
        "-v", "--verbose", action="store_true",
        help="show INFO-level log messages on stderr",
    )
    return parser

def count_and_rank(records, get_key):
    """Return (count, key) pairs for the records, ranked most-frequent first."""
    counts = {}
    for record in records:
        key = get_key(record)
        counts[key] = counts.get(key, 0) + 1

    pairs = [(count, key) for key, count in counts.items()]
    pairs.sort(key=by_count_then_name)
    return pairs

def total_and_rank(pairs, group_of):
    """Return (total, group) pairs, the counts totalled by group and ranked."""
    totals = {}
    for count, name in pairs:
        group = group_of[name]
        totals[group] = totals.get(group, 0) + count
    ranked = [(total, group) for group, total in totals.items()]
    ranked.sort(key=by_count_then_name)
    return ranked

"""
    pairs = []
    for key, count in counts.items():
        pairs.append((count, key))
    pairs.sort(key=by_count_then_name)
    return pairs
"""

def by_count_then_name(pair):
    """Sort key: busiest first, ties broken A-to-Z by name."""
    count, name = pair          # "name" is whatever was ranked: a username or an hour
    return (-count, name)       # busiest first (negated count), ties A->Z by name

def get_user(record):
    return record["user"]

def get_hour(record):
    return record["time"][:2]

def get_action(record):
    return record["action"]

def get_path(record):
    return record["path"]

def get_status(record):
    return record["status"]

"""
def get_user(record):
    return record.split()[1]

def get_hour(record):
    return record.split()[0][11:13]

def get_action(record):
    return record.split()[2]
"""

def main():
    args = build_parser().parse_args()

    # Configure logging once, before any log call. -v raises the level to INFO;
    # otherwise only WARNING and above show. Log messages go to stderr, so the
    # report on stdout stays clean when it is redirected to a file.
    logging.basicConfig(
        level=logging.INFO if args.verbose else logging.WARNING,
        format="%(levelname)s: %(message)s",
    )

# def main():
    # Read the access log into a list of records (one dict per event). A line
    # that does not match the pattern is skipped and logged, not crashed on.

    records = []
    with open(args.log) as f:
        for lineno, line in enumerate(f, start=1):
            match = re.fullmatch(LOG_LINE, line.strip())
            if match is None:
                log.warning("skipping malformed line %d in %s", lineno, args.log)
                continue
            records.append(match.groupdict())
    log.info("loaded %d records from %s", len(records), args.log)

    """
    with open("cloudbyte_access.log") as f:
        records = [re.fullmatch(LOG_LINE, line.strip()).groupdict() for line in f]
    """

    # Read the staff roster into a {username: department} lookup.
    with open(args.roster) as f:
        dept_of = {row["username"]: row["department"] for row in csv.DictReader(f)}

    """
    records = []
    with open("cloudbyte_access.log") as f:
        for line in f:
            records.append(line)
    """

    # Header: how many events, and the span from the first to the last.
    total = len(records)
    first = f"{records[0]["date"]} {records[0]["time"]}"
    last = f"{records[-1]["date"]} {records[-1]["time"]}"

    print("CloudByte Access Report")
    print(f"{total} events from {first} to {last}")
    print()

    # One reformatted line per event.
    for record in records:
        print(f"{record["date"]} {record["time"]} {record["user"]} {record["action"]}")

        """
        fields = record.split()
        date = fields[0][:10]
        time = fields[0][11:]
        print(f"{date} {time}  {fields[1]} {fields[2]}")
        """
    print()

    # Most active users.
    user_pairs = count_and_rank(records, get_user)
    print("Most active users")
    for rank, (count, username) in enumerate(user_pairs, start=1):
        print(f"  {rank}. {username}: {count} events")
    print()

    # Busiest hours.
    hour_pairs = count_and_rank(records, get_hour)
    print("Busiest hours")
    for count, hour in hour_pairs:
        print(f"  {hour}:00  {count} events")

    print()

    # Activity by type.
    action_pairs = count_and_rank(records, get_action)
    print("Activity by type")
    for rank, (count, action) in enumerate(action_pairs, start=1):
        print(f"  {rank}. {action}: {count} events")

    print()

    # Most active logins (login events only).
    logins = [r for r in records if get_action(r) == "login"]
    login_pairs = count_and_rank(logins, get_user)
    print("Most active logins")
    for rank, (count, username) in enumerate(login_pairs, start=1):
        print(f"  {rank}. {username}: {count} events")

    print()

    # Activity for one user (that person's events only) - only when --user is given.
    """
    for get_user(args.user) in records:
        if args.user:
                person = args.user 
                person_events = [r for r in records if get_user(r) == person]
                person_pairs = count_and_rank(person_events, get_action)
                print(f"Activity for {person}")
                for rank, (count, action) in enumerate(person_pairs, start=1):
                    print(f"  {rank}. {action}: {count} events")
        else:
            print("no --user given or no valid user; skipping the per-user report")
    """
    
    if args.user:
        person = args.user 
        person_events = [r for r in records if get_user(r) == person]
        person_pairs = count_and_rank(person_events, get_action)
        print(f"Activity for {person}")
        for rank, (count, action) in enumerate(person_pairs, start=1):
            print(f"  {rank}. {action}: {count} events")
    else:
        print("no --user given; skipping the per-user report")

    """
    person = "alice"
    person_events = [r for r in records if get_user(r) == person]
    person_pairs = count_and_rank(person_events, get_action)
    print(f"Activity for {person}")
    for rank, (count, action) in enumerate(person_pairs, start=1):
        print(f"  {rank}. {action}: {count} events")
    """
    print()

    # Activity by department (join the ranked user counts to the roster).
    dept_pairs = total_and_rank(user_pairs, dept_of)
    print("Activity by department")
    for rank, (count, department) in enumerate(dept_pairs, start=1):
        print(f"  {rank}. {department}: {count} events")

    print()
    
    # Most requested paths.
    path_pairs = count_and_rank(records, get_path)
    print("Most requested paths")
    for rank, (count, path) in enumerate(path_pairs, start=1):
        print(f"  {rank}. {path}: {count} requests")

    print()

    # Failed requests by department.
    failures = [r for r in records if get_status(r) != "200"]
    failed_pairs = count_and_rank(failures, get_user)
    failed_dept_pairs = total_and_rank(failed_pairs, dept_of)
    print("Failed requests by department")
    for rank, (count, department) in enumerate(failed_dept_pairs, start=1):
        print(f"  {rank}. {department}: {count} failed requests")

    print()

    # Failed requests by path.
    failed_path_pairs = count_and_rank(failures, get_path)
    print("Failed requests by path")
    for rank, (count, path) in enumerate(failed_path_pairs, start=1):
        print(f"  {rank}. {path}: {count} failed paths")

"""
    # Count how many events each user generated.
    user_counts = {}
    for record in records:
        username = record.split()[1]
        user_counts[username] = user_counts.get(username, 0) + 1

    # print(user_counts)

    # Rank the users from most to least active.
    user_pairs = []
    for username, count in user_counts.items():
        user_pairs.append((count, username))
    user_pairs.sort(reverse=True)
    # print(user_pairs)

    print("Most active users")
    print()

    for rank, (count, name) in enumerate(user_pairs, start=1):
        print(f"  {rank}. {name}: {count} events")
"""

if __name__ == "__main__":
    main()
    