# IP 
EC2 server’s IP address is stored under following folder X://user/wbsschool/IP

# BASH prompt
[ec2-user@ip-... ~]$ 

# access the ssh from BASH terminal
ssh -i ~/.ssh/cloudbyte-ops.pem ec2-user@<IP> 
The -i option takes the path to your key file, so ssh knows which key to use. AWS started the host from an Amazon Machine Image (AMI), a template that holds a server's operating system and the software installed on it. ec2-user is the default account on that AMI. <IP> is the address ent. The @ joins the account name to the address.

# Open one folder on the host ops
In ec2-user's home directory that's /home/ec2-user/ops

# Transfer 3 files to the host in ops: reporter + 2 data files
cloudbyte_report.py cloudbyte_access.log    users.csv
the report (stdout) sent into a file called host-report.txt
Copy /home/ec2-user/ops/host-report.txt from the host into your project folder on your laptop, next to laptop-report.txt.

# Check that the two reports are the same
diff finds no difference between laptop-report.txt and host-report.txt.

# set up a crontab to start the reporter on the host: every working day at 7:00 am (Berlin time zone)
cronie is the package, and crond is the daemon that comes with it. 
set the Berlin time zone

# stdout and stder
The report goes to standard output (stdout), the normal output channel, which is number 1. The log messages go to standard error (stderr), a second channel for messages about the run, which is number 2. Send the report (stdout) to /home/ec2-user/report.txt. Send the log messages (stderr) to /home/ec2-user/cron-report.err. Each file holds only its own output, and each run replaces both files.

# report.txt    cron-report.err
The files are the only way to check a scheduled run, and your entry gives you three things to read: what the run printed, which log messages it wrote, and when it ran.

# Four questions to ask on the host
The first one checks that a job exists. The other three read the files that the most recent run wrote. Is the entry still installed? crontab -l     When did it last run? ls -l     Did the run write a report, and is it the right one?    What did the run write to stderr? cron-report.err

# Check the first line of the report.
Run the command your notes give for the first line of report.txt. The first line should be CloudByte Access Report. If it prints nothing, the run stopped before it printed the report, so your change is still in place. Check step 5. If you see any other line, something went into the report before it. Check step 5. If the command in your notes doesn't show the first line, check step 2.