import json
from pathlib import Path
from task import Task


class Storage:
    """Handles loading and saving task data."""

    def __init__(self, path="data/tasks.json"):
        self.path = Path(path)
        self.path.parent.mkdir(exist_ok=True)

    def load(self):
        """Load existing tasks from JSON file."""
        try:
            if self.path.exists():
                content = self.path.read_text(encoding="utf-8")
                data = json.loads(content)
                return data
        except json.JSONDecodeError:
            return []
        return []

    def save(self, tasks):
        """Save current tasks to JSON file."""
        data = [t.to_dict() for t in tasks]
        content = json.dumps(data, indent=4)
        self.path.write_text(content, encoding="utf-8")
