# Task Summary and Progress Analyzer
# Program 2: Collect independent task information and generate a report.

CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")


def get_valid_title():
    """Ask for a non-empty task title."""
    title = input("Enter task title: ").strip()
    while not title:
        print("Task title cannot be empty.")
        title = input("Enter task title: ").strip()
    return title


def get_valid_category():
    """Ask for a category from the allowed options."""
    print("Categories:", ", ".join(CATEGORIES))
    category = input("Enter category: ").strip().title()
    while category not in CATEGORIES:
        print("Invalid category. Choose Study, Work, Personal, or Health.")
        category = input("Enter category: ").strip().title()
    return category


def get_valid_status():
    """Ask for a status from the allowed options."""
    print("Statuses:", ", ".join(STATUSES))
    status = input("Enter status: ").strip().title()
    while status not in STATUSES:
        print("Invalid status. Choose Pending or Completed.")
        status = input("Enter status: ").strip().title()
    return status


def collect_tasks():
    """Collect task records into a list of dictionaries."""
    count_text = input("How many tasks do you want to analyze? ").strip()
    while not count_text.isdigit():
        print("Please enter a valid whole number (0 or more).")
        count_text = input("How many tasks do you want to analyze? ").strip()

    count = int(count_text)
    task_list = []

    for number in range(1, count + 1):
        print(f"\nTask {number} of {count}")
        task = {
            "title": get_valid_title(),
            "category": get_valid_category(),
            "status": get_valid_status(),
        }
        task_list.append(task)

    return task_list


def generate_report(task_list):
    """Print totals, category counts, completion percentage, and task lists."""
    total = len(task_list)
    completed_tasks = [task for task in task_list if task["status"] == "Completed"]
    pending_tasks = [task for task in task_list if task["status"] == "Pending"]
    completion_percentage = (len(completed_tasks) / total * 100) if total else 0

    print("\n========== TASK PROGRESS REPORT ==========")
    print(f"Total tasks: {total}")
    print(f"Completed tasks: {len(completed_tasks)}")
    print(f"Pending tasks: {len(pending_tasks)}")
    print("\nTasks in each category:")
    for category in CATEGORIES:
        category_count = sum(1 for task in task_list if task["category"] == category)
        print(f"{category}: {category_count}")
    print(f"\nTask completion percentage: {completion_percentage:.1f}%")

    print("\nPending tasks:")
    if pending_tasks:
        for task in pending_tasks:
            print(f"- {task['title']} ({task['category']})")
    else:
        print("- None")

    print("\nCompleted tasks:")
    if completed_tasks:
        for task in completed_tasks:
            print(f"- {task['title']} ({task['category']})")
    else:
        print("- None")


def main():
    """Run the independent task summary analyzer."""
    task_list = collect_tasks()
    generate_report(task_list)


if __name__ == "__main__":
    main()
