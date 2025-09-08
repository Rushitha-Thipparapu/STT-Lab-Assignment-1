import subprocess
import pandas as pd
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

tokenizer = AutoTokenizer.from_pretrained("mamiksik/CommitPredictorT5")
model = AutoModelForSeq2SeqLM.from_pretrained("mamiksik/CommitPredictorT5")

def run(command):
    result = subprocess.run(command, capture_output=True, text=True)
    return result.stdout.strip()

def generate_fix_type(diff_text):
    if not diff_text or diff_text.isspace():
        return "General bug fix"
    
    inputs = tokenizer(diff_text, return_tensors="pt", truncation=True, max_length=512)
    outputs = model.generate(**inputs, max_length=64)
    prediction = tokenizer.decode(outputs[0], skip_special_tokens=True)
    return prediction.strip()

def rectify_message(original_msg, fix_type):
    if fix_type and fix_type.lower() not in original_msg.lower():
        return f"{original_msg.strip()} ({fix_type})"
    return original_msg

MAX_COMMITS = 400
commits = run(["git", "log", "--pretty=format:%H", f"-n{MAX_COMMITS}"]).splitlines()
rows = []

for i, commit in enumerate(commits, start=1):
    print(f"Processing commit {i}/{len(commits)}: {commit[:8]}...")

    msg = run(["git", "log", "-1", "--pretty=%s", commit])
    files = run(["git", "diff-tree", "--no-commit-id", "--name-only", "-r", commit]).splitlines()
    diff = run(["git", "show", commit])

    fix_type = generate_fix_type(diff)
    rectified_msg = rectify_message(msg, fix_type)

    for f in files:
        try:
            source_before = run(["git", "show", f"{commit}^:{f}"])
        except Exception:
            source_before = ""
        try:
            source_after = run(["git", "show", f"{commit}:{f}"])
        except Exception:
            source_after = ""

        rows.append({
            "Hash": commit,
            "Message": msg,
            "Filename": f,
            "Source Before": source_before,
            "Source After": source_after,
            "Diff": diff,
            "LLM Inference (Fix Type)": fix_type,
            "Rectified Message": rectified_msg
        })

df = pd.DataFrame(rows, columns=[
    "Hash",
    "Message",
    "Filename",
    "Source Before",
    "Source After",
    "Diff",
    "LLM Inference (Fix Type)",
    "Rectified Message"
])

df.to_excel("bug_fix_diffs.xlsx", index=False, engine="openpyxl")
print(f"Commit data saved to bug_fix_diffs.xlsx ({len(df)} rows)")