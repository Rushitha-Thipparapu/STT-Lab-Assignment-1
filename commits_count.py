import pandas as pd

df = pd.read_excel("bug_fix_diffs.xlsx")

total_commits = df["Hash"].nunique()
total_files = len(df)

avg_files_per_commit = df.groupby("Hash")["Filename"].count().mean()

fix_type_distribution = df["LLM Inference (Fix Type)"].value_counts()

top_files = df["Filename"].value_counts().head(10)
df["Extension"] = df["Filename"].str.split(".").str[-1]
top_extensions = df["Extension"].value_counts().head(10)

print(" Baseline Descriptive Statistics")
print(f"Total commits: {total_commits}")
print(f"Total files: {total_files}")
print(f"Average modified files per commit: {avg_files_per_commit:.2f}\n")

print("Distribution of fix types:")
print(fix_type_distribution, "\n")

print("Most frequently modified filenames:")
print(top_files, "\n")

print("Most frequently modified file extensions:")
print(top_extensions)
