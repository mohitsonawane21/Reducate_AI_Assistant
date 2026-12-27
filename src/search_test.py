
import json
from pathlib import Path

import faiss
from sentence_transformers import SentenceTransformer


PROJECT_DIR = Path(__file__).parent.parent
INDEX_PATH = PROJECT_DIR / "results" / "faiss.index"
METADATA_PATH = PROJECT_DIR / "results" / "metadata.json"

MODEL_NAME = "BAAI/bge-base-en-v1.5"


def search_document(question, top_k=5):
    model = SentenceTransformer(MODEL_NAME)

    index = faiss.read_index(str(INDEX_PATH))

    with open(METADATA_PATH, "r", encoding="utf-8") as file:
        chunks = json.load(file)

    query = "Represent this sentence for searching relevant passages: " + question

    query_embedding = model.encode(
        [query],
        normalize_embeddings=True,
        convert_to_numpy=True
    ).astype("float32")

    scores, indices = index.search(query_embedding, top_k)

    for rank, (score, idx) in enumerate(zip(scores[0], indices[0]), start=1):
        if idx < 0:
            continue

        result = chunks[idx]

        print(f"\nResult {rank}")
        print("Similarity score:", round(float(score), 4))
        print("Source page:", result["page"])
        print("Passage:", result["text"][:500])


if __name__ == "__main__":
    question = input("Ask a question about the AI Index Report: ")
    search_document(question)
