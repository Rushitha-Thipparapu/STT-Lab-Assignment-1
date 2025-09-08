import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("consolidated_commits_with_discrepancy.xlsx")

def classify_file(path):
    if path is None or path == "":
        return "Other"
    p = path.lower()
    if "test" in p or p.endswith("_test.py") or p.startswith("test_"):
        return "Test Code"
    elif "readme" in p:
        return "README"
    elif "license" in p:
        return "LICENSE"
    elif p.endswith((".py", ".java", ".cpp", ".js", ".c", ".cs")):
        return "Source Code"
    else:
        return "Other"

df["File_Type"] = df["New_File_Path"].fillna(df["Old_File_Path"]).apply(classify_file)

categories = ["Source Code", "Test Code", "README", "LICENSE"]
filtered = df[df["File_Type"].isin(categories)]

mismatch_counts = filtered[filtered["Discrepancy"] == "Yes"]["File_Type"].value_counts()

print("\nMismatch counts:")
for cat in categories:
    print(f"{cat}: {mismatch_counts.get(cat, 0)}")

plt.figure(figsize=(6,4))
mismatch_counts = mismatch_counts.reindex(categories, fill_value=0)  
mismatch_counts.plot(kind="bar", color="skyblue", edgecolor="black")
plt.title("Mismatch Counts")
plt.xlabel("File Type")
plt.ylabel("#Mismatches")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()