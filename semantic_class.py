import pandas as pd
import numpy as np

df = pd.read_excel("bug_fix_with_metrics_similarity.xlsx")  
semantic_threshold = 0.80
token_threshold = 0.75


df["Semantic_class"] = np.where(df["Semantic_Similarity"] >= semantic_threshold, "Minor", "Major")

print("Semantic Similarity Classification ")
print(df[["Hash", "Semantic_Similarity", "Semantic_class"]].head(5))  
print("\nSemantic Classification Counts:")
print(df["Semantic_class"].value_counts())

df["Token_class"] = np.where(df["Token_Similarity"] >= token_threshold, "Minor", "Major")

print("Token Similarity Classification")
print(df[["Hash", "Token_Similarity", "Token_class"]].head(5))  
print("\nToken Classification Counts:")
print(df["Token_class"].value_counts())

df["Classes_Agree"] = np.where(df["Semantic_class"] == df["Token_class"], "YES", "NO")

print("Agreement Between Semantic & Token Classifications")
print(df[["Hash", "Semantic_class", "Token_class", "Classes_Agree"]].head(5))
print("\nAgreement Counts:")
print(df["Classes_Agree"].value_counts())