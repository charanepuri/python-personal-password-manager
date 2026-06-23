# utils.py

import json
import os


def load_data(file_path):
    """Load data from JSON file."""
    if not os.path.exists(file_path):
        return []

    try:
        with open(file_path, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []


def save_data(file_path, data):
    """Save data to JSON file."""
    with open(file_path, "w") as file:
        json.dump(data, file, indent=4)