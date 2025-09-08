import csv
import subprocess

BUG_KEYWORDS = ["fix", "bug", "error", "issue", "patch"]

OUTPUT_FILE = "bug_fix_commits.csv"

def run_git_log():
    command = [
        "git", "log", "--all",
        "--pretty=format:%H|%s|%P",  
        "--name-only"                
    ]
    result = subprocess.run(command, capture_output=True, text=True, check=True)
    return result.stdout.split("\n")

def is_bug_fix(message):
    
    return any(keyword in message.lower() for keyword in BUG_KEYWORDS)

def parse_commits(log_lines):

    commits = []
    current_commit = None

    for line in log_lines:
        if "|" in line:  
            parts = line.split("|")
            commit_hash = parts[0]
            message = parts[1]
            parents = parts[2] if len(parts) > 2 else ""

            if is_bug_fix(message):
                current_commit = {
                    "Hash": commit_hash,
                    "Message": message,
                    "Parent Hashes": parents,
                    "Is Merge Commit?": "Yes" if len(parents.split()) > 1 else "No",
                    "Modified Files": []
                }
                commits.append(current_commit)

        elif line.strip() and current_commit:  
            current_commit["Modified Files"].append(line.strip())

    return commits

def save_to_csv(commits, filename):
    """Save commit information to a CSV file."""
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=[
            "Hash", "Message", "Parent Hashes", "Is Merge Commit?", "Modified Files"
        ])
        writer.writeheader()

        for commit in commits:
            writer.writerow({
                "Hash": commit["Hash"],
                "Message": commit["Message"],
                "Parent Hashes": commit["Parent Hashes"],
                "Is Merge Commit?": commit["Is Merge Commit?"],
                "Modified Files": "; ".join(commit["Modified Files"])
            })

print("Extracting bug-fixing commits...")

log_data = run_git_log()
bug_fix_commits = parse_commits(log_data)
save_to_csv(bug_fix_commits, OUTPUT_FILE)

print(f" Done! {len(bug_fix_commits)} bug-fixing commits saved to {OUTPUT_FILE}")