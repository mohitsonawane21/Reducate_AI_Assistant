
import json
from pathlib import Path

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer


PROJECT_DIR = Path(__file__).parent.parent
CHUNKS_PATH = PROJECT_DIR / "results" / "chunks.json"
INDEX_PATH = PROJECT_DIR / "results" / "faiss.index"
METADATA_PATH = PROJECT_DIR / "results" / "metadata.json"

MODEL_NAME = "BAAI/bge-base-en-v1.5"


def load_chunks():
    with open(CHUNKS_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def build_retriever():
    print("Loading text chunks...")
    chunks = load_chunks()

    print("Loading embedding model:", MODEL_NAME)
    model = SentenceTransformer(MODEL_NAME)

    texts = [chunk["text"] for chunk in chunks]

    print("Generating embeddings...")
    embeddings = model.encode(
        texts,
        batch_size=16,
        show_progress_bar=True,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    embeddings = np.asarray(embeddings, dtype="float32")

    print("Building FAISS index...")
    index = faiss.IndexFlatIP(embeddings.shape[1])
    index.add(embeddings)

    faiss.write_index(index, str(INDEX_PATH))

    with open(METADATA_PATH, "w", encoding="utf-8") as file:
        json.dump(chunks, file, ensure_ascii=False, indent=2)

    print("\nRetrieval index created successfully!")
    print("Total indexed chunks:", index.ntotal)
    print("Embedding dimensions:", embeddings.shape[1])


if __name__ == "__main__":
    build_retriever()
