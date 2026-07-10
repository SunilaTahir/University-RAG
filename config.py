import os
from dotenv import load_dotenv

# =====================================================
# Load Environment Variables
# =====================================================

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# =====================================================
# Gemini Models
# =====================================================

# Vision model for image understanding
VISION_MODEL = "gemini-2.5-flash"

# Chat model for final question answering
CHAT_MODEL = "gemini-2.5-flash"

# =====================================================
# Embedding Model
# =====================================================

EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"

# =====================================================
# PDF Rendering
# =====================================================

# Higher value = better image quality
# 2 is a good balance between quality and speed
RENDER_ZOOM = 2

# =====================================================
# Text Chunking
# =====================================================

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# =====================================================
# OCR
# =====================================================

# If OCR extracts more than this many characters,
# the page is considered mostly text.
OCR_TEXT_THRESHOLD = 450

# =====================================================
# OpenCV Filter
# =====================================================

# Minimum score required before sending
# a page to Gemini Vision.
CV_SCORE_THRESHOLD = 4

# =====================================================
# Cache
# =====================================================

USE_CACHE = True

# =====================================================
# Paths
# =====================================================

DATA_FOLDER = "data"

TEMP_FOLDER = "temp"

RENDER_FOLDER = os.path.join(
    TEMP_FOLDER,
    "rendered_pages"
)

CACHE_FOLDER = os.path.join(
    TEMP_FOLDER,
    "vision_cache"
)

VECTORSTORE_PATH = "vectorstore"

# =====================================================
# Create Required Folders Automatically
# =====================================================

os.makedirs(TEMP_FOLDER, exist_ok=True)
os.makedirs(RENDER_FOLDER, exist_ok=True)
os.makedirs(CACHE_FOLDER, exist_ok=True)
os.makedirs(VECTORSTORE_PATH, exist_ok=True)