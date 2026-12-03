"""Single-process JSON storage for the Flask training demo."""

import json
from pathlib import Path
from tempfile import NamedTemporaryFile

from dataman.store import MemoryStore


class JsonFileStore(MemoryStore):
    def __init__(self, path):
        super().__init__()
        self.path = Path(path)
        self.problems.update({
            f"p{number}": {
                "problem_id": f"p{number}",
                "prompt": f"{number} x 3 = ?",
                "answer": number * 3,
            }
            for number in range(2, 12)
        })
        self.practice_sets["bank"] = [f"p{number}" for number in range(1, 10)]
        if self.path.exists():
            state = json.loads(self.path.read_text(encoding="utf-8"))
            self.practice_sets = state["practice_sets"]
            self.sessions = state["sessions"]
            self.attempts = state["attempts"]
            self.results = state["results"]

    def save(self):
        state = {
            "practice_sets": self.practice_sets,
            "sessions": self.sessions,
            "attempts": self.attempts,
            "results": self.results,
        }
        temporary_path = None
        try:
            with NamedTemporaryFile(
                mode="w", encoding="utf-8", dir=self.path.parent,
                prefix=".dataman_store.", suffix=".tmp", delete=False,
            ) as temporary:
                temporary_path = Path(temporary.name)
                json.dump(state, temporary, indent=2)
            temporary_path.replace(self.path)
        finally:
            if temporary_path is not None:
                temporary_path.unlink(missing_ok=True)
