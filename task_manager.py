# CLI Task Manager
# Program 1: Manage tasks through a menu.

CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")
tasks = []
next_task_id = 1


def get_task_by_id(task_id):
    """Return a task with the given ID, or None if it does not exist."""
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def add_task():
    """Collect details and add a new task after validating input."""
    global next_task_id

    title = input("Enter task title: ").strip()
    while not title:
        print("Title cannot be empty.")
        title = input("Enter task title: ").strip()

    description = input("Enter task description: ").strip()
    while not description:
        print("Description cannot be empty.")
        description = input("Enter task description: ").strip()

    print("Categories:", ", ".join(CATEGORIES))
    category = input("Choose category: ").strip().title()
    while category not in CATEGORIES:
        print("Invalid category. Choose Study, Work, Personal, or Health.")
        category = input("Choose category: ").strip().title()

    task = {
        "id": next_task_id,
        "title": title,
        "description": description,
        "category": category,
        "status": "Pending",
    }
    tasks.append(task)
    print(f"Task added successfully. Task ID: {next_task_id}")
    next_task_id += 1


def display_task(task):
    """Print the details of one task."""
    print(f"\nID: {task['id']}")
    print(f"Title: {task['title']}")
    print(f"Description: {task['description']}")
    print(f"Category: {task['category']}")
    print(f"Status: {task['status']}")


def display_all_tasks():
    """Display every task or an empty-list message."""
    if not tasks:
        print("No tasks available.")
        return
    for task in tasks:
        display_task(task)


def search_task():
    """Search by numeric ID or by title."""
    search_text = input("Enter task ID or title to search: ").strip()
    if not search_text:
        print("Search cannot be empty.")
        return

    if search_text.isdigit():
        task = get_task_by_id(int(search_text))
        if task:
            display_task(task)
        else:
            print("Task not found.")
        return

    matches = [task for task in tasks if search_text.lower() in task["title"].lower()]
    if matches:
        for task in matches:
            display_task(task)
    else:
        print("Task not found.")


def update_task_status():
    """Update a task's status after validating its ID and status."""
    task_id_text = input("Enter task ID: ").strip()
    if not task_id_text.isdigit():
        print("Invalid task ID. Enter a number.")
        return

    task = get_task_by_id(int(task_id_text))
    if task is None:
        print("Task ID not found.")
        return

    print("Statuses:", ", ".join(STATUSES))
    status = input("Choose new status: ").strip().title()
    while status not in STATUSES:
        print("Invalid status. Choose Pending or Completed.")
        status = input("Choose new status: ").strip().title()

    task["status"] = status
    print("Task status updated successfully.")


def delete_task():
    """Delete a task using its ID."""
    task_id_text = input("Enter task ID to delete: ").strip()
    if not task_id_text.isdigit():
        print("Invalid task ID. Enter a number.")
        return

    task = get_task_by_id(int(task_id_text))
    if task is None:
        print("Task ID not found.")
        return

    tasks.remove(task)
    print(f"Task {task['id']} deleted successfully.")


def display_tasks_by_category():
    """Display tasks matching a selected category."""
    print("Categories:", ", ".join(CATEGORIES))
    category = input("Choose category: ").strip().title()
    if category not in CATEGORIES:
        print("Invalid category.")
        return

    matching_tasks = [task for task in tasks if task["category"] == category]
    if not matching_tasks:
        print(f"No tasks found in {category} category.")
        return
    for task in matching_tasks:
        display_task(task)


def count_tasks():
    """Print total, pending, and completed task counts."""
    total = len(tasks)
    pending = sum(1 for task in tasks if task["status"] == "Pending")
    completed = sum(1 for task in tasks if task["status"] == "Completed")
    print(f"Total tasks: {total}")
    print(f"Pending tasks: {pending}")
    print(f"Completed tasks: {completed}")


def show_menu():
    """Print the main application menu."""
    print("\n===== CLI TASK MANAGER =====")
    print("1. Add a new task")
    print("2. Display all tasks")
    print("3. Search for a task")
    print("4. Update task status")
    print("5. Delete a task")
    print("6. Display tasks by category")
    print("7. Count tasks")
    print("8. Exit")


def main():
    """Run the menu repeatedly until the user exits."""
    while True:
        show_menu()
        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            add_task()
        elif choice == "2":
            display_all_tasks()
        elif choice == "3":
            search_task()
        elif choice == "4":
            update_task_status()
        elif choice == "5":
            delete_task()
        elif choice == "6":
            display_tasks_by_category()
        elif choice == "7":
            count_tasks()
        elif choice == "8":
            print("Goodbye! Task Manager closed.")
            break
        else:
            print("Invalid menu choice. Please select 1-8.")


if __name__ == "__main__":
    main()
