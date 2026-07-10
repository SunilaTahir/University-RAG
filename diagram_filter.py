def is_complex_diagram(cv_result):
    """
    Decide whether a slide is worth sending to Gemini.

    Returns:
        True  -> Send to Gemini
        False -> Skip
    """

    score = cv_result["score"]
    lines = cv_result["lines"]
    circles = cv_result["circles"]
    components = cv_result["components"]
    rectangles = cv_result["rectangles"]
    large_objects = cv_result["large_objects"]

    # ---------------------------------------------------
    # Basic visual quality
    # ---------------------------------------------------

    if score < 6:
        return False

    # ---------------------------------------------------
    # Strong architecture / flowchart indicators
    # ---------------------------------------------------

    if lines >= 250:
        return True

    if circles >= 200:
        return True

    if components >= 150:
        return True

    # ---------------------------------------------------
    # Combination rule
    # ---------------------------------------------------

    if (
        lines >= 150
        and circles >= 100
        and rectangles >= 1
        and large_objects >= 1
    ):
        return True

    return False