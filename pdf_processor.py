import os
import fitz

from langchain_core.documents import Document

from config import (
    RENDER_FOLDER,
    RENDER_ZOOM
)

from utils import (
    ensure_folder,
    log
)

# =====================================================
# Extract Text
# =====================================================

def extract_text(pdf_path):
    """
    Extract text from every page.
    Returns LangChain Documents.
    """

    documents = []

    pdf = fitz.open(pdf_path)

    log(f"Reading: {os.path.basename(pdf_path)}")

    for page_num in range(len(pdf)):

        page = pdf.load_page(page_num)

        text = page.get_text("text").strip()

        if not text:
            continue

        documents.append(

            Document(

                page_content=text,

                metadata={

                    "source": os.path.basename(pdf_path),

                    "page": page_num + 1,

                    "type": "text"

                }

            )

        )

    pdf.close()

    log(f"Text Pages : {len(documents)}")

    return documents


# =====================================================
# Render Pages
# =====================================================

def render_pdf_pages(pdf_path):

    """
    Render every PDF page into PNG.
    """

    ensure_folder(RENDER_FOLDER)

    rendered_pages = []

    pdf = fitz.open(pdf_path)

    matrix = fitz.Matrix(RENDER_ZOOM, RENDER_ZOOM)

    pdf_name = os.path.splitext(
        os.path.basename(pdf_path)
    )[0]

    log(f"Rendering Pages : {pdf_name}")

    for page_number in range(len(pdf)):

        page = pdf.load_page(page_number)

        pix = page.get_pixmap(
            matrix=matrix,
            alpha=False
        )

        image_name = (
            f"{pdf_name}_page_{page_number+1}.png"
        )

        image_path = os.path.join(
            RENDER_FOLDER,
            image_name
        )

        pix.save(image_path)

        rendered_pages.append(

            {

                "path": image_path,

                "page": page_number + 1,

                "pdf": os.path.basename(pdf_path)

            }

        )

    pdf.close()

    log(f"Rendered Pages : {len(rendered_pages)}")

    return rendered_pages

# =====================================================
# Process Complete PDF
# =====================================================

def process_pdf(pdf_path):
    """
    Complete PDF processing pipeline.

    Returns:
        text_documents,
        rendered_pages
    """

    text_documents = extract_text(pdf_path)

    rendered_pages = render_pdf_pages(pdf_path)

    return text_documents, rendered_pages