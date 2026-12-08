# CloudByte Ops Reporter

A command-line tool that summarises CloudByte Solutions' operational activity.
Built across the Python chapter of the cloud bootcamp, one feature per section.
(Python Version 3.15.2 - no CloudByte Ops Reporter dependencies: requirements.txt: empty)

--help displays usage / positional argumants / options (s. copied below)
<img width="778" height="220" alt="image" src="https://github.com/user-attachments/assets/3e40aadb-ce43-4f56-a178-7ca7d7f21f23" />


## Running it
[from local repo folder: C:\Users\WBSCourse\cloud-course\python\cloudbyte-ops-reporter]
It reads CloudByte's access log (`cloudbyte_access.log`) and prints an access report: a header
with the event total and time span, then one tidy line per event.

It first ranks three views, most active users, busiest hours, and activity by type, all through one shared function. It then filters as well as ranks, with a login-activity view and a per-user breakdown built from list comprehensions. 

Moreover 
- it reads the staff roster from users.csv and joins it to the log to report activity by department;
- it parses the upgraded log with a regular expression and reports the most requested paths and the failed requests, by department and by path;
- it runs from the command line: give it a log path to read, --user NAME for one person's breakdown, and -v for extra detail. A line it can't read is skipped and logged instead of stopping the run;
- the reporter ran unattended on the host, for more infos see under docs/deploy-notes.md. (ssh -i ~/.ssh/cloudbyte-ops.pem ec2-user@3.71.184.182) - The EC2 instance has been DEACTIVATED in the meanwhile.

# Reporter´s output
~/cloud-course/python/scheduled-report.txt, scheduled run on a server (now deactivated): first lines as excerpt copied:

CloudByte Access Report
45 events from 2026-06-15 08:42:13 to 2026-06-15 17:58:02

2026-06-15 08:42:13 alice login
2026-06-15 08:45:01 bob login
2026-06-15 08:51:30 carol login
2026-06-15 09:03:22 dave login
2026-06-15 09:10:45 emma login
...

# Help by Claude Code
minor changes labeled when introduced with Claude Code´s help (eg CLAUDE.md file)

```
python3.15.2 cloudbyte_report.py
```
