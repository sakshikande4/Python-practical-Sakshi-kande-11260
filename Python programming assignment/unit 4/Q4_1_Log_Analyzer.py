from collections import Counter
from datetime import datetime

logs = [
    "2026-12-19 09:00:00 INFO Server started successfully",
    "2026-12-19 09:05:00 INFO User logged in",
    "2026-12-19 09:10:00 WARNING High memory usage",
    "2026-12-19 09:15:00 ERROR Database connection failed",
    "2026-12-19 09:20:00 INFO Request processed",
    "2026-12-19 09:25:00 INFO User logged out",
    "2026-12-19 09:30:00 WARNING Slow network detected",
    "2026-12-19 09:35:00 ERROR File not found",
    "2026-12-19 09:40:00 INFO Server running",
    "2026-12-19 09:45:00 INFO Request received",
    "2026-12-19 09:50:00 WARNING CPU usage high",
    "2026-12-19 09:55:00 ERROR Login failed",
    "2026-12-19 10:00:00 INFO User logged in",
    "2026-12-19 10:05:00 INFO Data saved",
    "2026-12-19 10:10:00 WARNING Low disk space",
    "2026-12-19 10:15:00 ERROR Server timeout",
    "2026-12-19 10:20:00 INFO Backup completed",
    "2026-12-19 10:25:00 INFO Server running",
    "2026-12-19 10:30:00 ERROR Access denied",
    "2026-12-19 10:35:00 WARNING High memory usage"
]

# Create server.log
with open("server.log", "w") as file:
    for log in logs:
        file.write(log + "\n")

# Read the log file
with open("server.log", "r") as file:
    content = file.read()

lines = content.splitlines()
words = content.split()

# Count severity levels
severity = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

for line in lines:
    for level in severity:
        if level in line:
            severity[level] += 1

# Find top 5 frequent words
word_count = Counter(word.lower() for word in words)
top_words = word_count.most_common(5)

# Generate report
report = f"""
SERVER LOG ANALYSIS REPORT

Total Lines: {len(lines)}
Total Words: {len(words)}
Total Characters: {len(content)}

INFO: {severity['INFO']}
WARNING: {severity['WARNING']}
ERROR: {severity['ERROR']}

Top 5 Frequent Words:
"""

for word, count in top_words:
    report += f"{word}: {count}\n"

with open("report.txt", "w") as file:
    file.write(report)

# Append execution timestamp
with open("audit.txt", "a") as file:
    file.write("Executed at: " + str(datetime.now()) + "\n")

print("Log analysis completed!")
print(report)