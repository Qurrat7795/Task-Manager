# Smart Task Manager

A simple, interactive **command-line task management application written in Python**.  
The program helps users create and organize tasks by priority, category, status, and due date, with useful search, filtering, deadline, and statistics features.

## Features

- **Add tasks** with:
  - Task name
  - Priority: High, Medium, or Low
  - Category: College, Work, Personal, or Other
  - Optional due date
- **View all tasks** with their status, priority, category, and deadline.
- **Edit tasks** and update their details.
- **Mark tasks as completed**.
- **Search tasks** by name, category, or priority.
- **Filter tasks** by:
  - Pending status
  - Completed status
  - High priority
  - College category
  - Work category
  - Personal category
- **View today's tasks** based on their due date.
- **View overdue tasks** automatically using the current date.
- **View task statistics**, including:
  - Total tasks
  - Completed tasks
  - Pending tasks
  - High-priority tasks
  - Overdue tasks
  - Completion rate
- **Delete tasks** with confirmation.
- Handles common invalid inputs and interruptions gracefully.

## Requirements

- Python **3.7+**
- No external packages are required.

The application uses Python's built-in `datetime` module for date validation and deadline calculations.

## Project Structure

```text
.
├── task_manager.py
└── README.md
```

## How to Run

1. Make sure Python is installed:

```bash
python --version
```

2. Open a terminal in the project directory.

3. Run the application:

```bash
python task_manager.py
```

On some systems, you may need:

```bash
python3 task_manager.py
```

## Main Menu

When the program starts, it displays the following menu:

```text
=============================================
             SMART TASK MANAGER
=============================================
1.  Add Task
2.  View Tasks
3.  Edit Task
4.  Mark Task as Completed
5.  Search Task
6.  Filter Tasks
7.  View Today's Tasks
8.  View Overdue Tasks
9.  View Statistics
10. Delete Task
11. Exit
=============================================
```

Select an option by entering its corresponding number.

## Date Format

When adding or editing a due date, use:

```text
DD-MM-YYYY
```

Example:

```text
25-08-2026
```

You can leave the due date empty if a task has no deadline.

## Example Workflow

A typical workflow might look like this:

1. Select **Add Task**.
2. Enter a task name such as `Complete Python Assignment`.
3. Select a priority.
4. Select a category.
5. Enter a due date.
6. Use **View Tasks** to review the task.
7. Use **Mark Task as Completed** when the work is finished.
8. Use **View Statistics** to see overall progress.

## Data Storage

Tasks are stored in a Python list while the program is running:

```python
tasks = []
```

Each task is represented as a dictionary containing:

```python
{
    "name": "Example Task",
    "completed": False,
    "priority": "High",
    "category": "College",
    "due_date": "25-08-2026"
}
```

### Important

This version uses **in-memory storage only**. Tasks are not saved to a file or database.  
All tasks will be lost when the program exits.

## Error Handling

The application includes input validation for common problems such as:

- Empty task names
- Duplicate task names
- Invalid menu selections
- Invalid task numbers
- Invalid priority selections
- Invalid dates
- Non-numeric input
- Keyboard interruption

Invalid priority and category selections during task creation are assigned default values of **Medium** and **Other**, respectively.

## Code Overview

The main functions are:

| Function | Purpose |
|---|---|
| `display_menu()` | Displays the main menu |
| `add_task()` | Creates a new task |
| `view_tasks()` | Displays all tasks |
| `edit_task()` | Updates an existing task |
| `mark_task_completed()` | Marks a task as completed |
| `search_task()` | Searches tasks by keyword |
| `filter_tasks()` | Filters tasks by status, priority, or category |
| `view_today_tasks()` | Shows tasks due today |
| `view_overdue_tasks()` | Shows unfinished overdue tasks |
| `show_statistics()` | Displays task progress statistics |
| `delete_task()` | Removes a task |
| `main()` | Controls the application loop |

## Limitations

- Tasks are not persistent and disappear after the program closes.
- The application is terminal/command-line based.
- There is no user account or authentication system.
- Filtering options are predefined.
- The task list is stored only in memory.

## Author

**Qurrat**

## License

This project does not currently specify a license. If you plan to publish or distribute it, consider adding an appropriate open-source license.
