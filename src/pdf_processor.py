
from pypdf import PdfReader
from pathlib import Path


def extract_pdf_pages(pdf_path):
    """Extract text from a PDF while preserving page numbers."""

    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    reader = PdfReader(str(pdf_path))
    pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        if text.strip():
            pages.append({
                "page": page_number,
                "text": text.strip()
            })

    return pages


if __name__ == "__main__":
    pdf_path = Path(__file__).parent.parent / "documents" / "hai_ai_index_report_2025.pdf"

    pages = extract_pdf_pages(pdf_path)

    print("PDF processing completed!")
    print("Total PDF pages:", len(PdfReader(str(pdf_path)).pages))
    print("Pages containing text:", len(pages))

    if pages:
        print("\nFirst page text preview:")
        print(pages[0]["text"][:500])
        print("Source page:", pages[0]["page"])
