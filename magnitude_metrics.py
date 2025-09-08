import pandas as pd
import torch
import torch.nn.functional as F
from transformers import AutoTokenizer, AutoModel
import sacrebleu

df = pd.read_excel("bug_fix_with_metrics.xlsx") 
print(f"Dataset loaded with {len(df)} rows")

tokenizer = AutoTokenizer.from_pretrained("microsoft/codebert-base")
model = AutoModel.from_pretrained("microsoft/codebert-base")
model.eval()  

def semantic_similarity(code_before, code_after):
    """Compute cosine similarity between embeddings of two code snippets using CodeBERT."""
    inputs = tokenizer([code_before, code_after], padding=True, truncation=True, return_tensors="pt", max_length=512)
    with torch.no_grad():
        outputs = model(**inputs)
        embeddings = outputs.last_hidden_state.mean(dim=1)  # mean pooling
    sim = F.cosine_similarity(embeddings[0:1], embeddings[1:2]).item()
    return sim

def token_similarity(code_before, code_after):
    try:
        bleu = sacrebleu.corpus_bleu([code_after], [[code_before]])
        return bleu.score
    except Exception:
        return 0.0


semantic_sims = []
token_sims = []

for i, row in df.iterrows():
    code_before = str(row["Source Before"])
    code_after = str(row["Source After"])
    
    sem_sim = semantic_similarity(code_before, code_after)
    semantic_sims.append(sem_sim)
    
    tok_sim = token_similarity(code_before, code_after)
    token_sims.append(tok_sim)
    
    if (i+1) % 50 == 0:
        print(f"Processed {i+1}/{len(df)} rows")

df["Semantic_Similarity"] = semantic_sims
df["Token_Similarity"] = token_sims


df.to_excel("bug_fix_with_metrics_similarity.xlsx", index=False, engine="openpyxl")
print("Semantic & Token similarity metrics added and saved to bug_fix_with_metrics_similarity.xlsx")
