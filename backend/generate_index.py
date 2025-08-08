import os
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from pathlib import Path

DOCUMENTS_DIR = "data/documents"
INDEX_DIR = "data/faiss_index"
os.makedirs(INDEX_DIR, exist_ok=True)

model = SentenceTransformer("all-MiniLM-L6-v2")
docs = []
filenames = []

for path in Path(DOCUMENTS_DIR).glob("*.txt"):
    with open(path, encoding="utf-8") as file:
        content = file.read()
        docs.append(content)
        filenames.append(path.name)

print("Generando embeddings...")
embeddings = model.encode(docs, show_progress_bar=True)

index = faiss.IndexFlatL2(embeddings.shape[1])
index.add(np.array(embeddings))
faiss.write_index(index, f"{INDEX_DIR}/index.faiss")

with open(f"{INDEX_DIR}/filenames.txt", "w") as file:
    for name in filenames:
        file.write(name + "\n")

print("Indice FAISS creado con exito")
