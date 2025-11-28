import requests
import numpy as np
import pandas as pd
from joblib import load 
from sklearn.metrics.pairwise import cosine_similarity

# --- SETUP (Zaroori Settings) ---
OLLAMA_URL = "http://localhost:11434/api/embed"
OLLAMA_MODEL = "bge-m3"
LLM_MODEL = "llama3" # Jawab dene wala model
TOP_RESULTS = 5 
# ---

# Function: Embedding Banana
def create_embedding(text_list):
    """Sawaal ko vector mein badalta hai."""
    r = requests.post(OLLAMA_URL, json={"model": OLLAMA_MODEL, "input": text_list}, timeout=60)
    r.raise_for_status() 
    return r.json()["embeddings"]

# --- MAIN RAG LOGIC ---

print("Loading embedded data...")
# 1. Saved Data Load Karna (joblib.load)
df = load('embeddings.joblib')
print(f"Data loaded successfully. Total chunks: {len(df)}")

print("\n--- Starting RAG Query ---")
incoming_query = input("Ask a Question: ")

# 2. Retrieval (R) Logic: Context Dhundhna
question_embedding = create_embedding([incoming_query])[0] 
chunk_embeddings_matrix = np.vstack(df['embedding']) 
similarities = cosine_similarity(chunk_embeddings_matrix, [question_embedding]).flatten()
max_indx = similarities.argsort()[::-1][0:TOP_RESULTS] 
new_df = df.loc[max_indx] 

# LLM ko bhejne ke liye Context aur Instructions banana
context_data = new_df[["title", "start", "text"]].to_json(orient="records")

# 3. Prompt Banana (Instructions)
final_prompt = f"""
You are a helpful Python course assistant. Answer the user's question only based on the following video chunks.
Also tell the user the video title and the start time (in seconds) where they can find the answer.
If the context does not have the answer, say: 'Sorry, I don't have enough information on that topic.'

QUESTION: {incoming_query}
CONTEXT CHUNKS:
{context_data}
"""

# 4. Generation (G) Logic: Final Jawab Nikalwana
print("\n--- Generating Final Answer with LLama 3 ---")

# LLM API Call (Seedha aur Simple)
r = requests.post("http://localhost:11434/api/generate", json={
    "model": LLM_MODEL, 
    "prompt": final_prompt,
    "stream": False 
})
r.raise_for_status()
final_answer = r.json()['response'].strip()

# Final Answer Print Karna
print("\n🤖 LLAMA 3 FINAL ANSWER:")
print("----------------------------")
print(final_answer)
print("----------------------------")