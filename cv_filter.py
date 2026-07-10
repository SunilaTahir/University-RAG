import cv2
import numpy as np

from config import CV_SCORE_THRESHOLD


# =====================================================
# Edge Density
# =====================================================

def edge_density(gray):

    edges = cv2.Canny(gray, 100, 200)

    return np.count_nonzero(edges) / edges.size


# =====================================================
# Line Detection
# =====================================================

def detect_lines(gray):

    edges = cv2.Canny(gray, 50, 150)

    lines = cv2.HoughLinesP(
        edges,
        rho=1,
        theta=np.pi / 180,
        threshold=80,
        minLineLength=50,
        maxLineGap=10
    )

    return 0 if lines is None else len(lines)


# =====================================================
# Rectangle Detection
# =====================================================

def detect_rectangles(binary):

    contours, _ = cv2.findContours(
        binary,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    rectangles = 0

    for cnt in contours:

        if cv2.contourArea(cnt) < 1000:
            continue

        peri = cv2.arcLength(cnt, True)

        approx = cv2.approxPolyDP(
            cnt,
            0.02 * peri,
            True
        )

        if len(approx) == 4:
            rectangles += 1

    return rectangles


# =====================================================
# Circle Detection
# =====================================================

def detect_circles(gray):

    circles = cv2.HoughCircles(
        gray,
        cv2.HOUGH_GRADIENT,
        dp=1.2,
        minDist=20,
        param1=50,
        param2=30,
        minRadius=10,
        maxRadius=80
    )

    return 0 if circles is None else circles.shape[1]


# =====================================================
# Connected Components
# =====================================================

def connected_components(binary):

    total, _, _, _ = cv2.connectedComponentsWithStats(binary)

    return total


# =====================================================
# White Space Ratio
# =====================================================

def white_ratio(binary):

    return np.count_nonzero(binary) / binary.size


# =====================================================
# Large Objects
# =====================================================

def detect_large_objects(binary):

    contours, _ = cv2.findContours(
        binary,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    count = 0

    for cnt in contours:

        if cv2.contourArea(cnt) > 5000:
            count += 1

    return count


# =====================================================
# Analyze Page
# =====================================================

def analyze_visual_page(image_path):

    image = cv2.imread(image_path)

    if image is None:

        return {
            "is_visual": False,
            "score": 0
        }

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    blur = cv2.GaussianBlur(
        gray,
        (5, 5),
        0
    )

    _, binary = cv2.threshold(
        blur,
        220,
        255,
        cv2.THRESH_BINARY
    )

    edge_ratio = edge_density(blur)

    line_count = detect_lines(blur)

    rectangle_count = detect_rectangles(binary)

    circle_count = detect_circles(blur)

    component_count = connected_components(binary)

    white = white_ratio(binary)

    large_objects = detect_large_objects(binary)

    score = 0

    if edge_ratio > 0.02:
        score += 1

    if line_count > 80:
        score += 1

    if rectangle_count >= 1:
        score += 1

    if circle_count >= 5:
        score += 1

    if component_count > 250:
        score += 1

    if 0.35 < white < 0.85:
        score += 1

    if large_objects >= 1:
        score += 1

    print()
    print(f"Edge Ratio      : {edge_ratio:.3f}")
    print(f"Lines           : {line_count}")
    print(f"Rectangles      : {rectangle_count}")
    print(f"Circles         : {circle_count}")
    print(f"Large Objects   : {large_objects}")
    print(f"Components      : {component_count}")
    print(f"White Ratio     : {white:.2f}")
    print(f"Visual Score    : {score}")

    return {
        "is_visual": score >= CV_SCORE_THRESHOLD,
        "score": score,
        "edge_ratio": edge_ratio,
        "lines": line_count,
        "rectangles": rectangle_count,
        "circles": circle_count,
        "components": component_count,
        "white_ratio": white,
        "large_objects": large_objects
    }