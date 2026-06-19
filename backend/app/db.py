import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

def load_index(index_path="faiss_index.bin"):
    return faiss.read_index(index_path)

def load_dataset(file_path="synthetic_posts.json"):
    with open(file_path, "r") as f:
        return json.load(f)

def search_posts(query, top_k=5):
    model = SentenceTransformer("all-MiniLM-L6-v2")
    index = load_index()
    data = load_dataset()

    query_vector = model.encode([query], convert_to_numpy=True)
    distances, indices = index.search(query_vector, top_k)

    results = [data[i] for i in indices[0]]
    return results

if __name__ == "__main__":
    query = input("Enter your search query: ")
    results = search_posts(query)
    print("\nTop matches:\n")
    for r in results:
        print(f"User: {r['user']}")
        print(f"Message: {r['message']}")
        print(f"Timestamp: {r['timestamp']}\n")
