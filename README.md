# CloudByte Ops Reporter

A command-line tool that summarises CloudByte Solutions' operational activity.
Built across the Python chapter of the cloud bootcamp, one feature per section.

## Running it
It reads CloudByte's access log (`cloudbyte_access.log`) and prints an access report: a header
with the event total and time span, then one tidy line per event.

It now ranks three views, most active users, busiest hours, and activity by type, all through one shared function. It filters as well as ranks, with a login-activity view and a per-user breakdown built from list comprehensions. 

Moreover 
- it reads the staff roster from users.csv and joins it to the log to report activity by department;
- it parses the upgraded log with a regular expression and reports the most requested paths and the failed requests, by department and by path;
- it runs from the command line: give it a log path to read, --user NAME for one person's breakdown, and -v for extra detail. A line it can't read is skipped and logged instead of stopping the run;
- the reporter runs unattended on the host, for more infos see under docs/deploy-notes.md. (ssh -i ~/.ssh/cloudbyte-ops.pem ec2-user@3.71.184.182)

```
python3 cloudbyte_report.py
```