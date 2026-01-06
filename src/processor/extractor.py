import fitz  # PyMuPDF

def get_pdf_blocks(pdf_path):
    """Extracts text blocks along with their coordinates."""
    doc = fitz.open(pdf_path)
    pages_data = []
    
    for page in doc:
        # "dict" returns a nested structure: blocks > lines > spans
        # Spans contain the actual text, font, and bbox
        page_dict = page.get_text("dict")
        pages_data.append({
            "width": page.rect.width,
            "height": page.rect.height,
            "blocks": page_dict["blocks"]
        })
    doc.close()
    return pages_data