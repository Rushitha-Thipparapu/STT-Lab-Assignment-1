from pydriller import Repository
import pandas as pd
import tempfile, os

os.environ["TMPDIR"] = tempfile.gettempdir()

repos = [
    "https://github.com/amdegroot/ssd.pytorch",
    "https://github.com/adamchainz/django-cors-headers",
    "https://github.com/geerlingguy/ansible-for-devops"
]

rows = []

for repo_url in repos:
    print(f"\n Mining repository: {repo_url}")
    
    for commit in Repository(repo_url).traverse_commits():
        parent_sha = commit.parents[0] if commit.parents else None

        for mod in commit.modified_files:
            old_fp = mod.old_path if mod.old_path else ""
            new_fp = mod.new_path if mod.new_path else ""

            diff_hist = mod.diff if mod.diff else ""
            diff_hist2 = "\n".join(
                [line.strip() for line in diff_hist.splitlines() if line.strip() != ""]
            )

            diff_parsed = mod.diff_parsed
            diff_myers1 = ""
            if diff_parsed:
                removed = [f"- {line}" for _, line in diff_parsed["deleted"]]
                added = [f"+ {line}" for _, line in diff_parsed["added"]]
                diff_myers1 = "\n".join(removed + added)

            discrepancy = "No" if diff_myers1.strip() == diff_hist2.strip() else "Yes"

            rows.append({
                "Repository": repo_url,
                "Commit_SHA": commit.hash,
                "Parent_SHA": parent_sha,
                "Commit_Message": commit.msg,
                "Old_File_Path": old_fp,
                "New_File_Path": new_fp,
                "diff_myers": diff_myers1,
                "diff_hist": diff_hist2,
                "Discrepancy": discrepancy
            })

df = pd.DataFrame(rows)

df.to_excel("consolidated_commits_with_discrepancy.xlsx", index=False, engine="openpyxl")
print(f"\n Saved consolidated_commits_with_discrepancy.xlsx with {len(df)} rows")
