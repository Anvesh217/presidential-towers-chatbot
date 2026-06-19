import json
from sentence_transformers import SentenceTransformer
import numpy as np
import faiss

def load_data(file_path="synthetic_posts.json"):
    with open(file_path, "r") as f:
        data = json.load(f)
    return data

def create_embeddings(data):
    model = SentenceTransformer("all-MiniLM-L6-v2")
    messages = [item["message"] for item in data]
    embeddings = model.encode(messages, convert_to_numpy=True)
    return embeddings, messages

def build_faiss_index(embeddings):
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)
    return index

def save_index(index, file_path="faiss_index.bin"):
    faiss.write_index(index, file_path)
    print(f"FAISS index saved to {file_path}")

if __name__ == "__main__":
    data = load_data()
    embeddings, messages = create_embeddings(data)
    index = build_faiss_index(embeddings)
    save_index(index)
