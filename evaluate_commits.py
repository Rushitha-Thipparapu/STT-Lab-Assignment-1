import csv
import sys
import matplotlib.pyplot as plt
import re

# Increase CSV field size limit
csv.field_size_limit(sys.maxsize)

input_file = "bug_fix_diffs.xlsx"

precise_count = 0
total_count = 0

# Define pattern for precise commit messages
pattern = re.compile(
    r"\b(fix|fixes|bug|bugs|error|errors|issue|issues|patch|patched|resolve|resolved|correct|corrected|typo|typos)\b",
    re.IGNORECASE
)

with open(input_file, newline="", encoding="utf-8") as infile:
    reader = csv.DictReader(infile)
    for row in reader:
        msg = row.get("Message", "").strip().lower()
        if msg:
            if pattern.search(msg):   # keyword match
                precise_count += 1
        total_count += 1

# Hit rate calculation
hit_rate = (precise_count / total_count) * 100 if total_count > 0 else 0

# Final results only
print(f"Total Commits: {total_count}")
print(f"Precise Messages: {precise_count}")
print(f"Hit Rate: {hit_rate:.2f}%")

# Bar plot
plt.bar(["Precise", "Imprecise"], [precise_count, total_count - precise_count])
plt.title("RQ1: Developer Commit Message Precision")
plt.ylabel("Number of Commits")
plt.show()
