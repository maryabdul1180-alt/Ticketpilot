import os
import re

POLICY_FOLDER = "policies"

def load_policies():
    chunks = []
    for filename in os.listdir(POLICY_FOLDER):
        if filename.endswith(".txt"):
            path = os.path.join(POLICY_FOLDER, filename)
            with open(path, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line:
                        chunks.append({"source": filename, "text": line})
    return chunks

def search_policies(question, top_k=3):
    chunks = load_policies()
    words = set(re.findall(r"[a-z0-9]+", question.lower()))
    scored = []
    for chunk in chunks:
        chunk_words = set(re.findall(r"[a-z0-9]+", chunk["text"].lower()))
        score = len(words & chunk_words)
        if score > 0:
            scored.append((score, chunk))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [chunk for score, chunk in scored[:top_k]]

if __name__ == "__main__":
    question = input("Ask a policy question: ")
    results = search_policies(question)
    if not results:
        print("No matching policy found.")
    for r in results:
        print(f"[{r['source']}] {r['text']}")
