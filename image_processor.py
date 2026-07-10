import os
import json
import time

from PIL import Image
from google import genai
from google.genai.errors import ClientError
from langchain_core.documents import Document

from config import (
    GOOGLE_API_KEY,
    VISION_MODEL,
    CACHE_FOLDER
)

# =====================================================
# Gemini Client
# =====================================================

client = genai.Client(api_key=GOOGLE_API_KEY)

# Create cache folder if it doesn't exist
os.makedirs(CACHE_FOLDER, exist_ok=True)


# =====================================================
# Analyze Single Image
# =====================================================

def analyze_image(image_info):

    image_path = image_info["path"]
    page = image_info["page"]
    pdf_name = image_info["pdf"]

    image_name = os.path.basename(image_path)

    cache_file = os.path.join(
        CACHE_FOLDER,
        image_name + ".json"
    )

    # -------------------------------------------------
    # Use Cache if Available
    # -------------------------------------------------

    if os.path.exists(cache_file):

        with open(cache_file, "r", encoding="utf-8") as f:
            cached = json.load(f)

        print("   -> Loaded from cache")

        return Document(
            page_content=cached["description"],
            metadata={
                "source": pdf_name,
                "page": page,
                "type": "vision"
            }
        )

    # -------------------------------------------------
    # Load Image
    # -------------------------------------------------

    image = Image.open(image_path)

    prompt = """
You are analyzing a university lecture slide.

The slide text is extracted separately.

Do NOT repeat slide text.

Only describe:

- diagrams
- architectures
- flowcharts
- graphs
- tables
- mathematical figures
- educational illustrations
- relationships between objects

Explain what the visual content teaches.

If there is no useful visual information, reply ONLY:

NO_VISUAL_INFORMATION
"""

    # -------------------------------------------------
    # Gemini Retry Loop
    # -------------------------------------------------

    MAX_RETRIES = 5

    retry = 0

    while retry < MAX_RETRIES:                                                                               

        try:

            response = client.models.generate_content(
                model=VISION_MODEL,
                contents=[prompt, image]
            )

            description = response.text.strip()

            break

        except Exception as e:

            error = str(e)

            if "429" in error:

                print("\nRate Limit Reached")
                print("Waiting 30 seconds...\n")
                time.sleep(30)
                continue

            elif "503" in error:

                print("\nGemini Server Busy")
                print("Waiting 20 seconds...\n")
                time.sleep(20)
                continue

            else:
                raise


    # -------------------------------------------------
    # Save Cache
    # -------------------------------------------------

    with open(cache_file, "w", encoding="utf-8") as f:

        json.dump(
            {
                "description": description
            },
            f,
            ensure_ascii=False,
            indent=4
        )

    # -------------------------------------------------
    # Return LangChain Document
    # -------------------------------------------------

    return Document(
        page_content=description,
        metadata={
            "source": pdf_name,
            "page": page,
            "type": "vision"
        }
    )


# =====================================================
# Analyze All Images
# =====================================================

def analyze_all_images(rendered_pages):

    vision_docs = []

    total = len(rendered_pages)

    for i, image in enumerate(rendered_pages, start=1):

        print(f"Analyzing Page {i}/{total}")

        try:

            doc = analyze_image(image)

            if doc is None:
                continue

            if doc.page_content.strip() != "NO_VISUAL_INFORMATION":

                vision_docs.append(doc)

        except Exception as e:

            print(f"Skipped Page {image['page']}")

            print(e)

    print(f"\nVision Documents Created: {len(vision_docs)}\n")

    return vision_docs