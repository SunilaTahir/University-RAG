import easyocr

# =====================================================
# EasyOCR Reader
# =====================================================

reader = easyocr.Reader(
    ['en'],
    gpu=False
)


# =====================================================
# Count OCR Characters
# =====================================================

def get_text_density(image_path):
    """
    Returns total number of OCR characters found.
    """

    result = reader.readtext(image_path)

    total_chars = 0

    for item in result:
        text = item[1]
        total_chars += len(text)

    return total_chars


# =====================================================
# Detect Text-only Slide
# =====================================================

def is_text_only(image_path):
    """
    Returns True if the page mostly contains text.
    """

    chars = get_text_density(image_path)

    print("OCR Characters :", chars)

    return chars > 350


# =====================================================
# Detect Visual Slide
# =====================================================

def has_visual_text(image_path):
    """
    Returns True if the page is likely to contain
    diagrams / figures instead of only text.
    """

    chars = get_text_density(image_path)

    print("OCR Characters :", chars)

    # Too much text → probably text-only slide
    if chars > 350:
        return False

    return True