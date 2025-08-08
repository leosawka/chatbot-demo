import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from pathlib import Path

model = SentenceTransformer("all-MiniLM-L6-v2")

DOCUMENTS_DIR = "data/documents"
INDEX_PATH = "data/faiss_index/index.faiss"
FILENAMES_PATH = "data/faiss_index/filenames.txt"
THRESHOLD = 0.75

model = SentenceTransformer("all-MiniLM-L6-v2")

index = faiss.read_index(INDEX_PATH)

docs = []
with open(FILENAMES_PATH, encoding="utf-8") as file:
    filenames = [line.strip() for line in file]

for name in filenames:
    path = Path(DOCUMENTS_DIR) / name
    with open(path, encoding="utf-8") as file:
        docs.append(file.read())

def get_relevant_context(question: str):
    q_embedding = model.encode([question])
    distances, indices = index.search(np.array(q_embedding), k=1)
    if distances[0][0] > 1 - THRESHOLD:
        return docs[indices[0][0]]
    return None