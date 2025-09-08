import pandas as pd
import csv
from radon.metrics import mi_visit
from radon.complexity import cc_visit
from radon.raw import analyze


df = pd.read_excel("bug_fix_diffs.xlsx")   
print(f" Dataset loaded with {len(df)} rows")


def compute_metrics(source_code: str):
    """Compute Maintainability Index (MI), Cyclomatic Complexity (CC), and LOC for given source code."""
    try:
        # Maintainability Index
        mi = mi_visit(source_code, True)

        # Cyclomatic Complexity (average per block)
        blocks = cc_visit(source_code)
        avg_cc = sum(b.complexity for b in blocks) / len(blocks) if blocks else 0

        # Lines of Code
        raw = analyze(source_code)
        loc = raw.loc

        return mi, avg_cc, loc
    except Exception:
        return None, None, None


mi_before, cc_before, loc_before = [], [], []
mi_after, cc_after, loc_after = [], [], []

for i, row in df.iterrows():
    mi_b, cc_b, loc_b = compute_metrics(str(row["Source Before"]))
    mi_before.append(mi_b)
    cc_before.append(cc_b)
    loc_before.append(loc_b)

    mi_a, cc_a, loc_a = compute_metrics(str(row["Source After"]))
    mi_after.append(mi_a)
    cc_after.append(cc_a)
    loc_after.append(loc_a)


df["MI_Before"] = mi_before
df["CC_Before"] = cc_before
df["LOC_Before"] = loc_before

df["MI_After"] = mi_after
df["CC_After"] = cc_after
df["LOC_After"] = loc_after

print("Metrics added to dataframe")

df.to_excel("bug_fix_with_metrics.xlsx", index=False, engine="openpyxl")
print("Final dataset saved as bug_fix_with_metrics.csv")
