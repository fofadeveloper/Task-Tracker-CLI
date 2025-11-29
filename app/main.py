from manager import TaskManager
from storage import Storage
from task import Task


def main():
    """Main CLI loop for the Task Tracker application."""

    storage = Storage()
    manager = TaskManager()

    # Load tasks from previous session
    saved_tasks = storage.load()
    for item in saved_tasks:
        manager.tasks.append(Task(item["title"], item["status"]))

    print("=== Task Tracker ===")

    while True:
        print("\nOption:")
        print("1. Add Task")
        print("2. Mark Task as Done")
        print("3. List Pending Tasks")
        print("4. List Completed Tasks")
        print("5. Quit")

        choice = input("Choose an option: ")

        if choice == "1":
            title = input("Task title: ")
            manager.add_task(title)
            storage.save(manager.tasks)
            print("Task added.")

        elif choice == "2":
            title = input("Task title: ")
            if manager.mark_task_done(title):
                storage.save(manager.tasks)
                print("Task marked as done.")
            else:
                print("Task not found.")

        elif choice == "3":
            manager.list_pending()

        elif choice == "4":
            manager.list_done()

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
