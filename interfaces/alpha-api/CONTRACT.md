# alpha-api: storage contract

- `load(path)` returns `{"next": N, "tasks": [{"id", "text", "done"}]}`; a missing file is an empty list.
- `add(path, text)` returns the new id; empty text raises `ValueError` and saves nothing.
- `complete(path, id)` marks the task done; an unknown id raises `KeyError` and changes nothing.
