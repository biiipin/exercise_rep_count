import json
import os
from typing import Dict, List

EXERCISES = ["pushup", "squat", "jumpingjack", "skipping"]
MAX_ENTRIES = 5


class LeaderboardManager:
    def __init__(self, path: str):
        self.path = path
        os.makedirs(os.path.dirname(path), exist_ok=True)
        if not os.path.exists(path):
            self._save({ex: [] for ex in EXERCISES})

    def _load(self) -> Dict[str, List]:
        with open(self.path, "r") as f:
            content = f.read().strip()
        if not content:
            data = {ex: [] for ex in EXERCISES}
            self._save(data)
            return data
        return json.loads(content)

    def _save(self, data: Dict):
        with open(self.path, "w") as f:
            json.dump(data, f, indent=2)

    def add_score(self, exercise: str, name: str, score: int):
        data = self._load()
        entries = data.get(exercise, [])

        # Update existing player or append
        for entry in entries:
            if entry["name"].lower() == name.lower():
                if score > entry["score"]:
                    entry["score"] = score
                break
        else:
            entries.append({"name": name, "score": score})

        # Sort descending, keep top MAX_ENTRIES
        entries.sort(key=lambda x: x["score"], reverse=True)
        data[exercise] = entries[:MAX_ENTRIES]
        self._save(data)

    def get_all(self) -> Dict[str, List]:
        return self._load()