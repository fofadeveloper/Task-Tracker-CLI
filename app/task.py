class Task:
    """Represents a single task."""

    def __init__(self, title, status="Pending"):
        """Initialize a task with its title and status."""
        self.title = title
        self.status = status

    def mark_done(self):
        """Mark the task as complete."""
        self.status = "Done"

    def to_dict(self):
        """Convert the Task object to a dictionary for JSON."""
        return {
            "title": self.title,
            "status": self.status
        }
