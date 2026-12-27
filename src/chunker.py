
import json
from pathlib import Path
from pdf_processor import extract_pdf_pages

PROJECT_DIR = Path(__file__).parent.parent
PDF_PATH = PROJECT_DIR / "documents" / "hai_ai_index_report_2025.pdf"
OUTPUT_PATH = PROJECT_DIR / "results" / "chunks.json"

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 150
MIN_CHUNK_LENGTH = 200

def create_chunks(pages):
    chunks = []

    for page_data in pages:
        text = page_data["text"]
        page_number = page_data["page"]

        start = 0

        while start < len(text):
            end = start + CHUNK_SIZE
            chunk_text = text[start:end].strip()

            if len(chunk_text) >= MIN_CHUNK_LENGTH:
                chunks.append({
                    "chunk_id": len(chunks) + 1,
                    "page": page_number,
                    "text": chunk_text
                })

            start += CHUNK_SIZE - CHUNK_OVERLAP

    return chunks


if __name__ == "__main__":
    print("Reading PDF...")
    pages = extract_pdf_pages(PDF_PATH)

    print("Creating improved text chunks...")
    chunks = create_chunks(pages)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
        json.dump(chunks, file, ensure_ascii=False, indent=2)

    print("\nImproved chunking completed!")
    print("Total chunks:", len(chunks))
    print("Saved to:", OUTPUT_PATH)
