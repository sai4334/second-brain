import json
import os

MEMORY_FILE = "memory/brain.json"


def load_memory():
    # Create file if missing
    if not os.path.exists(MEMORY_FILE):
        data = {"history": [], "tasks": []}
        with open(MEMORY_FILE, "w") as f:
            json.dump(data, f, indent=4)
        return data

    # If file exists but is empty → reset it
    try:
        with open(MEMORY_FILE, "r") as f:
            content = f.read().strip()
            if not content:
                raise ValueError("Empty file")
            return json.loads(content)

    except Exception:
        data = {"history": [], "tasks": []}
        with open(MEMORY_FILE, "w") as f:
            json.dump(data, f, indent=4)
        return data


def save_memory(data):
    with open(MEMORY_FILE, "w") as f:
        json.dump(data, f, indent=4)