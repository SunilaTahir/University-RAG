import os

from pdf_processor import process_pdf
from visual_filter import process_visual_pages

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# ==========================================
# Folder containing PDFs
# ==========================================

DATA_FOLDER = "data"

# ==========================================
# Load all documents
# ==========================================

all_documents = []

for file in os.listdir(DATA_FOLDER):

    if not file.endswith(".pdf"):
        continue

    pdf_path = os.path.join(DATA_FOLDER, file)

    print("\n" + "=" * 60)
    print(f"Processing {file}")
    print("=" * 60)

    # -----------------------------
    # Extract Text + Render Images
    # -----------------------------

    text_docs, rendered_pages = process_pdf(pdf_path)

    print(f"Text Documents   : {len(text_docs)}")
    print(f"Rendered Pages   : {len(rendered_pages)}")

    # -----------------------------
    # Process ONLY Visual Pages
    # -----------------------------

    vision_docs = process_visual_pages(rendered_pages)

    print(f"Vision Documents : {len(vision_docs)}")

    # -----------------------------
    # Merge
    # -----------------------------

    all_documents.extend(text_docs)
    all_documents.extend(vision_docs)

print("\nTotal Documents :", len(all_documents))

# ==========================================
# Split Documents
# ==========================================

print("\nSplitting Documents...")

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks = splitter.split_documents(all_documents)

print("Chunks Created :", len(chunks))

# ==========================================
# Embeddings
# ==========================================

print("\nLoading Embedding Model...")

embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-small-en-v1.5"
)

# ==========================================
# Create Vector Store
# ==========================================

print("\nCreating FAISS Index...")

db = FAISS.from_documents(
    chunks,
    embeddings
)

db.save_local("vectorstore")

print("\nFAISS Saved Successfully!")
print("Location : vectorstore/")