# Project Studio: CLI Task Manager

**Repository:** `python-cli-task-manager`  
**Author:** Meerab Ijaz  
**GitHub Username:** `meerabaejaz`  
**GitHub Repository URL:** https://github.com/meerabaejaz/python-cli-task-manager  
**Email Address:** meerabijaz.dev@gmail.com

## Project Overview

The CLI Task Manager is a Python command-line project for organizing daily tasks. It supports task creation, viewing, searching, status updates, deletion, category filtering, and task counts. A second independent program collects task data and creates a progress report.

## Programs

### 1. `task_manager.py` — CLI Task Manager

This interactive menu-based program allows users to:

- Add a task with a title, description, category, unique ID, and initial `Pending` status.
- Display all tasks or a message when the list is empty.
- Search tasks by ID or title.
- Update a task to `Pending` or `Completed`.
- Delete a task by ID.
- Filter tasks by `Study`, `Work`, `Personal`, or `Health`.
- Count total, pending, and completed tasks.
- Continue using the menu until Exit is selected.

Tasks are held in a list of dictionaries while the program is running. They are not saved to a file or database, so they reset when the program closes.

### 2. `task_summary_analyzer.py` — Task Summary and Progress Analyzer

This program works independently and asks the user how many tasks to analyze. For each task, it collects a title, category, and status, then reports:

- Total, completed, and pending tasks.
- Number of tasks in each category.
- Completion percentage.
- Lists of pending and completed tasks.

It supports zero tasks and validates task titles, categories, statuses, and the task count.

## Python Concepts Used

- **Variables and data types:** Store task details, counts, and user choices.
- **Input/output:** `input()` gathers information and `print()` displays menus and reports.
- **Conditions:** `if`, `elif`, and `else` control menu choices and validation.
- **Loops:** `while` repeats the menu and validation; `for` collects and displays tasks.
- **Functions:** Separate operations into reusable, clearly named functions.
- **Parameters and return values:** Functions receive task lists or return validated information.
- **Scope:** The manager uses a global task list and next-ID counter; other values are local to functions.
- **String handling:** `.strip()` removes surrounding spaces and `.title()` normalizes category/status input.
- **Lists and list operations:** `.append()`, `.remove()`, list filtering, and `len()` manage task collections.
- **Tuples:** Fixed category and status choices are stored as tuples.
- **Searching/filtering:** Tasks are matched by ID/title and filtered by category/status.
- **Validation/error handling:** Invalid menu options, IDs, titles, categories, statuses, and counts are handled without accepting incorrect values.
- **Formatted output:** f-strings make task details and reports readable.

## How to Run Both Programs

Install Python 3 if it is not already installed. Open a terminal or command prompt in the project folder.

Run Program 1:

```bash
python task_manager.py
```

Run Program 2 separately:

```bash
python task_summary_analyzer.py
```

On some systems, use `python3` instead of `python`.

## Sample Input and Output

### Program 1: `task_manager.py`

Example interaction (shortened):

```text
===== CLI TASK MANAGER =====
1. Add a new task
2. Display all tasks
3. Search for a task
4. Update task status
5. Delete a task
6. Display tasks by category
7. Count tasks
8. Exit
Enter your choice (1-8): 1
Enter task title: Revise Python
Enter task description: Practice functions and loops
Categories: Study, Work, Personal, Health
Choose category: Study
Task added successfully. Task ID: 1

Enter your choice (1-8): 7
Total tasks: 1
Pending tasks: 1
Completed tasks: 0
```

### Program 2: `task_summary_analyzer.py`

Example input:

```text
How many tasks do you want to analyze? 2

Task 1 of 2
Enter task title: Revise Python
Categories: Study, Work, Personal, Health
Enter category: Study
Statuses: Pending, Completed
Enter status: Completed

Task 2 of 2
Enter task title: Organize notes
Categories: Study, Work, Personal, Health
Enter category: Personal
Statuses: Pending, Completed
Enter status: Pending
```

Example report:

```text
========== TASK PROGRESS REPORT ==========
Total tasks: 2
Completed tasks: 1
Pending tasks: 1

Tasks in each category:
Study: 1
Work: 0
Personal: 1
Health: 0

Task completion percentage: 50.0%

Pending tasks:
- Organize notes (Personal)

Completed tasks:
- Revise Python (Study)
```

## Unit Cases & Test Cases with Test Results

**Testing note:** The cases below are test plans and expected results, not claimed execution results. Run both programs and update the **Actual Result** and **Status** columns based on your own execution before submitting. Do not claim a test passed unless you have run it.

### Program 1 — `task_manager.py`

| Test | Scenario / Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| P1-01 | Add task with valid title, description, and Study category | Task added with unique ID and Pending status | To be tested | Not run |
| P1-02 | Enter blank title | Prompt repeats; blank title is rejected | To be tested | Not run |
| P1-03 | Enter blank description | Prompt repeats; blank description is rejected | To be tested | Not run |
| P1-04 | Enter invalid category while adding | Invalid choice rejected; prompt repeats | To be tested | Not run |
| P1-05 | Display tasks with an empty list | “No tasks available.” message | To be tested | Not run |
| P1-06 | Search for existing ID/title | Matching task details displayed | To be tested | Not run |
| P1-07 | Search for unavailable ID/title | “Task not found.” message | To be tested | Not run |
| P1-08 | Update existing task to Completed | Status updated successfully | To be tested | Not run |
| P1-09 | Update with invalid/nonexistent ID | Error message; no task changed | To be tested | Not run |
| P1-10 | Delete existing task | Task removed and confirmation displayed | To be tested | Not run |
| P1-11 | Delete unavailable ID | Error message displayed | To be tested | Not run |
| P1-12 | Enter invalid menu option | Invalid choice message; menu continues | To be tested | Not run |
| P1-13 | Select Exit | Goodbye message; program ends | To be tested | Not run |
| P1-14 | Count zero/varied tasks | Correct total, pending, and completed counts | To be tested | Not run |
| P1-15 | Filter a category with matching/no tasks | Matching tasks or no-results message | To be tested | Not run |

### Program 2 — `task_summary_analyzer.py`

| Test | Scenario / Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| P2-01 | Enter multiple valid tasks | Records collected and summary displayed | To be tested | Not run |
| P2-02 | Enter task count 0 | Zero counts, 0.0% completion, and None lists | To be tested | Not run |
| P2-03 | Enter invalid/negative task count | Invalid count rejected; prompt repeats | To be tested | Not run |
| P2-04 | Enter blank task title | Blank title rejected; prompt repeats | To be tested | Not run |
| P2-05 | Enter invalid category | Invalid category rejected; prompt repeats | To be tested | Not run |
| P2-06 | Enter invalid status | Invalid status rejected; prompt repeats | To be tested | Not run |
| P2-07 | All tasks Completed | Completed count equals total; 100.0% | To be tested | Not run |
| P2-08 | All tasks Pending | Pending count equals total; 0.0% | To be tested | Not run |
| P2-09 | Mixed Pending and Completed tasks | Counts, lists, and percentage are correct | To be tested | Not run |
| P2-10 | Multiple tasks in same category | Category count includes all matching tasks | To be tested | Not run |

## Author Details

- **Name:** Meerab Ijaz
- **GitHub Username:** `meerabaejaz`
- **GitHub Repository:** https://github.com/meerabaejaz/python-cli-task-manager
- **Email:** meerabijaz.dev@gmail.com

## Project Structure

```text
python-cli-task-manager/
├── task_manager.py
├── task_summary_analyzer.py
└── README.md
```
