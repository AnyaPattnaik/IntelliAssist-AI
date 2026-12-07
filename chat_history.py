
import json
import os

HISTORY_FILE = "chat_history.json"


def load_conversations():
    """Load previously saved conversations."""

    if not os.path.exists(HISTORY_FILE):
        return {}

    with open(HISTORY_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_conversations(conversations):
    """Save conversations to a JSON file."""

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(conversations, file, indent=4)
