import os
import json


# =====================================================
# Create Folder
# =====================================================

def ensure_folder(path):
    """
    Create folder if it doesn't exist.
    """
    os.makedirs(path, exist_ok=True)


# =====================================================
# Save JSON
# =====================================================

def save_json(path, data):
    """
    Save dictionary to JSON file.
    """

    with open(path, "w", encoding="utf-8") as f:
        json.dump(
            data,
            f,
            indent=4,
            ensure_ascii=False
        )


# =====================================================
# Load JSON
# =====================================================

def load_json(path):
    """
    Load JSON file.
    """

    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


# =====================================================
# Check Cache
# =====================================================

def cache_exists(path):
    return os.path.exists(path)


# =====================================================
# Logger
# =====================================================

def log(message):
    print(f"[INFO] {message}")


def warn(message):
    print(f"[WARNING] {message}")


def success(message):
    print(f"[SUCCESS] {message}")