'''Generate a sample server log file ( server.log ) with at least 20 lines containing timestamps, severity 
levels ( INFO , WARNING , ERROR ), and messages. Using with statements and different file modes, parse the
file to count total lines, words, characters, and each severity level; extract the top 5 most frequent 
words; write a formatted report to report.txt ; and append an execution timestamp log to audit.txt .'''


import re
from datetime import datetime
from collections import Counter

# ------------------------------------------------
# 1. Generate sample server.log file
# ------------------------------------------------

sample_logs = [
    "2026-12-17 09:00:01 INFO Server started successfully",
    "2026-12-17 09:01:12 INFO User login successful",
    "2026-12-17 09:02:15 WARNING High memory usage detected",
    "2026-12-17 09:03:20 ERROR Database connection failed",
    "2026-12-17 09:04:10 INFO Database connection restored",
    "2026-12-17 09:05:30 INFO User logout successful",
    "2026-12-17 09:06:45 WARNING Disk space running low",
    "2026-12-17 09:07:50 ERROR File upload failed",
    "2026-12-17 09:08:15 INFO Request processed successfully",
    "2026-12-17 09:09:25 INFO Server response normal",
    "2026-12-17 09:10:35 WARNING Slow network detected",
    "2026-12-17 09:11:40 ERROR Authentication failed",
    "2026-12-17 09:12:50 INFO User login successful",
    "2026-12-17 09:13:55 INFO Backup completed successfully",
    "2026-12-17 09:14:10 WARNING CPU usage high",
    "2026-12-17 09:15:20 ERROR Database query failed",
    "2026-12-17 09:16:30 INFO New user registered",
    "2026-12-17 09:17:40 INFO Server running normally",
    "2026-12-17 09:18:50 WARNING Memory usage high",
    "2026-12-17 09:19:55 ERROR Server timeout occurred",
    "2026-12-17 09:20:10 INFO Request completed successfully",
    "2026-12-17 09:21:20 INFO User logout successful",
    "2026-12-17 09:22:30 WARNING Network connection unstable",
    "2026-12-17 09:23:40 ERROR Login service unavailable",
    "2026-12-17 09:24:50 INFO Server stopped successfully"
]

# Write mode (w): creates or overwrites the file
with open("server.log", "w") as file:
    for log in sample_logs:
        file.write(log + "\n")

print("Sample server.log file created successfully!")


# ------------------------------------------------
# 2. Read and analyze server.log
# ------------------------------------------------

total_lines = 0
total_words = 0
total_characters = 0

severity_count = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

word_frequency = Counter()

# Read mode (r): reads the existing log file
with open("server.log", "r") as file:

    for line in file:
        total_lines += 1
        total_characters += len(line)

        words = line.split()
        total_words += len(words)

        # Count word frequency (ignore case and punctuation)
        for word in words:
            clean_word = re.sub(r"[^a-zA-Z0-9]", "", word).lower()
            if clean_word:
                word_frequency[clean_word] += 1

        # Count severity levels
        if " INFO " in line:
            severity_count["INFO"] += 1
        elif " WARNING " in line:
            severity_count["WARNING"] += 1
        elif " ERROR " in line:
            severity_count["ERROR"] += 1


# ------------------------------------------------
# 3. Find top 5 most frequent words
# ------------------------------------------------

top_words = word_frequency.most_common(5)


# ------------------------------------------------
# 4. Generate formatted report
# ------------------------------------------------

report = "\n========== SERVER LOG ANALYSIS REPORT ==========\n"
report += f"Report Generated: {datetime.now()}\n"
report += "------------------------------------------------\n"
report += f"Total Lines      : {total_lines}\n"
report += f"Total Words      : {total_words}\n"
report += f"Total Characters : {total_characters}\n"

report += "\nSeverity Level Count:\n"
report += f"INFO    : {severity_count['INFO']}\n"
report += f"WARNING : {severity_count['WARNING']}\n"
report += f"ERROR   : {severity_count['ERROR']}\n"

report += "\nTop 5 Most Frequent Words:\n"

for word, count in top_words:
    report += f"{word:<15} : {count}\n"

report += "================================================\n"

# Write mode (w): creates or overwrites report.txt
with open("report.txt", "w") as file:
    file.write(report)


# ------------------------------------------------
# 5. Append execution timestamp to audit.txt
# ------------------------------------------------

execution_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# Append mode (a): adds a new entry without deleting old entries
with open("audit.txt", "a") as file:
    file.write(f"Log analysis executed at: {execution_time}\n")


# ------------------------------------------------
# 6. Display final report
# ------------------------------------------------

print(report)
print("report.txt created successfully!")
print("Execution timestamp added to audit.txt")
