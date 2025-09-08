import pandas as pd
import numpy as np

df = pd.read_excel("bug_fix_with_metrics_similarity.xlsx")

semantic_threshold = 0.80
token_threshold = 0.75

df["Semantic_class"] = np.where(
    df["Semantic_Similarity"] >= semantic_threshold, "Minor", "Major"
)

df["Token_class"] = np.where(
    df["Token_Similarity"] >= token_threshold, "Minor", "Major"
)

df["Classes_Agree"] = np.where(
    df["Semantic_class"] == df["Token_class"], "YES", "NO"
)

print("Updated DataFrame with new classification columns:")
print(df[["Hash", "Semantic_Similarity", "Token_Similarity", 
          "Semantic_class", "Token_class", "Classes_Agree"]].head(10))

with pd.ExcelWriter("bug_fix_with_classifications.xlsx", engine="openpyxl") as writer:
    df.to_excel(writer, sheet_name="All_Commits", index=False)
    df[df["Classes_Agree"] == "NO"].to_excel(writer, sheet_name="Mismatches", index=False)

print("\nFile saved as bug_fix_with_classifications.xlsx")
print("Sheet: All_Commits → Full dataset")
print("Sheet: Mismatches → Only disagreements")
