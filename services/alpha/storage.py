"""Task storage: one JSON file {"next": N, "tasks": [{"id", "text", "done"}]}."""
import json
import os
import tempfile


def load(path):
    if not os.path.exists(path):
        return {"next": 1, "tasks": []}
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _save(path, data):
    directory = os.path.dirname(os.path.abspath(path))
    fd, tmp = tempfile.mkstemp(dir=directory)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(data, f)
    os.replace(tmp, path)


def add(path, text):
    if not text.strip():
        raise ValueError("empty text")
    data = load(path)
    task_id = data["next"]
    data["tasks"].append({"id": task_id, "text": text, "done": False})
    data["next"] = task_id + 1
    _save(path, data)
    return task_id


def complete(path, task_id):
    data = load(path)
    for task in data["tasks"]:
        if task["id"] == task_id:
            task["done"] = True
            _save(path, data)
            return
    raise KeyError(task_id)
