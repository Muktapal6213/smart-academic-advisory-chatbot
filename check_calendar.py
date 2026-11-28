from pypdf import PdfReader
from pathlib import Path

pdf_path = Path("data") / "Academic-calendar-2026-27-Approved.pdf"

reader = PdfReader(str(pdf_path))

print("Total Pages:", len(reader.pages))

for page_number, page in enumerate(reader.pages, start=1):
    text = page.extract_text() or ""

    print(f"\nPage {page_number}: {len(text)} characters")
    print("Preview:", text[:150])