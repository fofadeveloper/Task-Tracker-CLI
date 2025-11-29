from task import Task


class TaskManager:
    """Handless storing, updating and listing tasks."""

    def __init__(self):
        self.tasks = []

    def add_task(self, title):
        """Add a new task to the title."""
        self.tasks.append(Task(title))

    def mark_task_done(self, title):
        """Mark a specific task as done."""
        for task in self.tasks:
            if task.title == title:
                task.mark_done()
                return True
        return False

    def list_pending(self):
        """Print all tasks with status Pending."""
        print("\n=== Pending Tasks ===")
        pending = [t for t in self.tasks if t.status == "Pending"]
        if not pending:
            print("No pending tasks.")
        for task in pending:
            print(f"- {task.title}")

    def list_done(self):
        """Print all tasks with status Done."""
        print("\n=== Completed Tasks ===")
        done = [t for t in self.tasks if t.status == "Done"]
        if not done:
            print("No completed Tasks.")
        for task in done:
            print(f"- {task.title}")
