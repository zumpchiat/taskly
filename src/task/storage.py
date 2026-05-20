import json
import os

FILE = "tasks.json"


def load() -> dict:
    if not os.path.exists(FILE):
        return {"next_id": 1, "tasks": []}
    with open(FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {"next_id": 1, "tasks": []}


def save(data: dict) -> None:
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)