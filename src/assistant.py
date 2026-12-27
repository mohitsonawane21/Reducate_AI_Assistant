
import json
from pathlib import Path

import faiss
import ollama
from sentence_transformers import SentenceTransformer

PROJECT_DIR = Path(__file__).parent.parent
INDEX_PATH = PROJECT_DIR / "results" / "faiss.index"
METADATA_PATH = PROJECT_DIR / "results" / "metadata.json"

MODEL_NAME = "BAAI/bge-base-en-v1.5"
LLM_NAME = "qwen2.5:1.5b"

REFUSAL = "I cannot find sufficient information in the provided document."


class OfflineAIAssistant:

    def __init__(self):
        print("Loading embedding model...")
        self.embedding_model = SentenceTransformer(MODEL_NAME)

        print("Loading FAISS index...")
        self.index = faiss.read_index(str(INDEX_PATH))

        with open(METADATA_PATH, "r", encoding="utf-8") as file:
            self.chunks = json.load(file)

        print("AI Assistant is ready!")

    def retrieve(self, question, top_k=5):
        query = (
            "Represent this sentence for searching relevant passages: "
            + question
        )

        embedding = self.embedding_model.encode(
            [query],
            normalize_embeddings=True,
            convert_to_numpy=True
        ).astype("float32")

        scores, indices = self.index.search(embedding, top_k)

        results = []

        for score, idx in zip(scores[0], indices[0]):
            if idx >= 0:
                chunk = self.chunks[idx]
                results.append({
                    "page": chunk["page"],
                    "text": chunk["text"],
                    "score": float(score)
                })

        return results

    def verify_evidence(self, question, passages):
        context = "\n\n".join(
            f"[PDF PAGE {item['page']}]\n{item['text']}"
            for item in passages
        )

        prompt = f"""
You are a strict document evidence checker.

Determine whether the supplied passages directly contain
the answer to the question.

Rules:
- Answer YES only if the passages explicitly support the
  requested fact.
- A person's name in a contributor list does not prove
  that the person created a system.
- Do not infer relationships from unrelated information.
- Similar words or numbers are not sufficient evidence.
- If the requested fact is absent, answer NO.

PASSAGES:
{context}

QUESTION:
{question}

Reply with exactly YES or NO.
"""

        response = ollama.chat(
            model=LLM_NAME,
            messages=[{"role": "user", "content": prompt}],
            options={"temperature": 0}
        )

        result = response["message"]["content"].strip().upper()

        return result.startswith("YES")

    def ask(self, question):
        passages = self.retrieve(question)

        if not passages:
            return REFUSAL, passages

        supported = self.verify_evidence(question, passages)

        if not supported:
            return REFUSAL, passages

        context = "\n\n".join(
            f"[PDF PAGE {item['page']}]\n{item['text']}"
            for item in passages
        )

        prompt = f"""
You are a strict evidence-based document research assistant.

Answer using ONLY the supplied document passages.

Rules:
1. Every factual claim must be supported by the passages.
2. Never guess or use outside knowledge.
3. Do not combine unrelated names, dates or numbers.
4. Do not invent quotations, statistics or page numbers.
5. If the answer is not directly supported, reply exactly:
   {REFUSAL}
6. Keep the answer concise.

DOCUMENT PASSAGES:
{context}

QUESTION:
{question}

ANSWER:
"""

        response = ollama.chat(
            model=LLM_NAME,
            messages=[{"role": "user", "content": prompt}],
            options={"temperature": 0}
        )

        answer = response["message"]["content"].strip()

        if not answer or REFUSAL in answer:
            return REFUSAL, passages

        unique_pages = sorted({
            item["page"] for item in passages
        })

        citations = ", ".join(
            f"PDF Page {page}" for page in unique_pages
        )

        answer += f"\n\nRetrieved source references: {citations}"

        return answer, passages


if __name__ == "__main__":

    assistant = OfflineAIAssistant()

    while True:
        question = input("\nAsk a question (type exit to quit): ")

        if question.strip().lower() == "exit":
            break

        if not question.strip():
            continue

        answer, sources = assistant.ask(question)

        print("\nAI ANSWER:\n")
        print(answer)

        print("\nRETRIEVED SOURCES:")

        for source in sources:
            print(
                f"PDF Page {source['page']} "
                f"(Score: {source['score']:.4f})"
            )
