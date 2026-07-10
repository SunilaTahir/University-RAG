from cv_filter import analyze_visual_page
from ocr_filter import has_visual_text
from image_processor import analyze_image
from diagram_filter import is_complex_diagram

def process_visual_pages(rendered_pages):
    """
    Pipeline

    OpenCV (Visual Score >= 6)
            ↓
    OCR (Less than threshold text)
            ↓
    Gemini Vision
    """

    vision_docs = []

    total = len(rendered_pages)

    for i, page in enumerate(rendered_pages, start=1):

        print(f"\nPage {i}/{total}")

        # =====================================================
        # Stage 1 : OpenCV
        # =====================================================

        cv_result = analyze_visual_page(page["path"])

        if cv_result["score"] < 6:
            print(f'OpenCV -> Skip (Score = {cv_result["score"]})')
            continue

        print(f'OpenCV -> Passed (Score = {cv_result["score"]})')

        # -------------------------
        # Diagram Complexity
        # -------------------------

        if not is_complex_diagram(cv_result):

            print("Diagram Filter -> Skip")

            continue

        print("Diagram Filter -> Passed")
        # =====================================================
        # Stage 2 : OCR
        # =====================================================

        if not has_visual_text(page["path"]):
            print("OCR -> Skip")
            continue

        print("OCR -> Passed")

        # =====================================================
        # Stage 3 : Gemini Vision
        # =====================================================

        print("Gemini -> Processing")

        doc = analyze_image(page)

        if doc.page_content != "NO_VISUAL_INFORMATION":
            vision_docs.append(doc)

    return vision_docs