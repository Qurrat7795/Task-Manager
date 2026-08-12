# ============================================================
# Smart Task Manager CLI Application
# Author: Qurrat
# Description:
# A simple, interactive command-line task management application written in Python.  
# The program helps users create and organize tasks by priority, category, status, and due date, with useful search, filtering, deadline, and statistics features.
# ============================================================

# List to store all tasks
tasks = []


# ------------------------------------------------------------
# Function to display the main menu
# ------------------------------------------------------------
from datetime import datetime
def display_menu():

    print("\n" + "=" * 45)
    print("             SMART TASK MANAGER")
    print("=" * 45)

    print("1.  Add Task")
    print("2.  View Tasks")
    print("3.  Edit Task")
    print("4.  Mark Task as Completed")
    print("5.  Search Task")
    print("6.  Filter Tasks")
    print("7.  Sort Tasks")
    print("8.  View Today's Tasks")
    print("9.  View Overdue Tasks")
    print("10. View Statistics")
    print("11. Delete Task")
    print("12. Exit")

    print("=" * 45)


# ------------------------------------------------------------
# Function to add a new task
# ------------------------------------------------------------
def add_task():
    try:
        task_name = input("Enter task name: ").strip()

        if task_name == "":
            print("Task name cannot be empty!")
            return

        if any(task["name"].lower() == task_name.lower() for task in tasks):
            print("Task already exists.")
            return

        print("\nSelect Priority:")
        print("1. High")
        print("2. Medium")
        print("3. Low")

        priority_choice = input("Enter choice: ")

        if priority_choice == "1":
            priority = "High"
        elif priority_choice == "2":
            priority = "Medium"
        elif priority_choice == "3":
            priority = "Low"
        else:
            print("Invalid priority. Setting priority to Medium.")
            priority = "Medium"

        print("\nSelect Category:")
        print("1. College")
        print("2. Work")
        print("3. Personal")
        print("4. Other")

        category_choice = input("Enter choice: ")

        if category_choice == "1":
            category = "College"
        elif category_choice == "2":
            category = "Work"
        elif category_choice == "3":
            category = "Personal"
        elif category_choice == "4":
            category = "Other"
        else:
            print("Invalid category. Setting category to Other.")
            category = "Other"

        while True:

            due_date = input(
                "\nEnter due date (DD-MM-YYYY) or press Enter to skip: "
            ).strip()

            if due_date == "":
                break

            try:
                datetime.strptime(due_date, "%d-%m-%Y")
                break

            except ValueError:
                print("Invalid date format. Please use DD-MM-YYYY.")
        task = {
            "name": task_name,
            "completed": False,
            "priority": priority,
            "category": category,
            "due_date": due_date
        }

        tasks.append(task)

        print("Task added successfully!")

    except Exception as e:
        print("Error:", e)


# ------------------------------------------------------------
# Function to display all tasks
# ------------------------------------------------------------
def view_tasks():

    if len(tasks) == 0:
        print("\nNo tasks available.")
        return

    print("\n================ TASK LIST ================")

    for index, task in enumerate(tasks, start=1):

        status = "Completed" if task["completed"] else "Pending"

        due = task["due_date"] if task["due_date"] else "No deadline"

        print(
            f"{index}. {task['name']}\n"
            f"   Status   : {status}\n"
            f"   Priority : {task['priority']}\n"
            f"   Category : {task['category']}\n"
            f"   Due Date : {due}"
        )

        print("-" * 45)

    print("=" * 45)


# ------------------------------------------------------------
# Function to mark a task as completed
# ------------------------------------------------------------
def mark_task_completed():

    if len(tasks) == 0:
        print("No tasks available.")
        return

    view_tasks()

    try:

        task_number = int(input("Enter task number to complete: "))

        if task_number < 1 or task_number > len(tasks):
            print("Invalid task number!")
            return

        if tasks[task_number - 1]["completed"]:
            print("Task is already completed.")
        else:
            tasks[task_number - 1]["completed"] = True
            print("Task marked as completed!")

    except ValueError:
        print("Please enter a valid number.")

    except Exception as e:
        print("Error:", e)

# ------------------------------------------------------------
# Function to edit a task
# ------------------------------------------------------------
def edit_task():

    if len(tasks) == 0:
        print("No tasks available.")
        return

    view_tasks()

    try:
        num = int(input("Enter task number to edit: "))

        if num < 1 or num > len(tasks):
            print("Invalid task number!")
            return

        task = tasks[num - 1]

        print("\nLeave input empty to keep the current value.")

        new_name = input(
            f"Task name [{task['name']}]: "
        ).strip()

        if new_name:
            task["name"] = new_name

        print("\nPriority")
        print("1. High")
        print("2. Medium")
        print("3. Low")

        priority_choice = input(
            f"Priority [{task['priority']}]: "
        ).strip()

        if priority_choice == "1":
            task["priority"] = "High"
        elif priority_choice == "2":
            task["priority"] = "Medium"
        elif priority_choice == "3":
            task["priority"] = "Low"

        new_category = input(
            f"Category [{task['category']}]: "
        ).strip()

        if new_category:
            task["category"] = new_category

        new_due_date = input(
            f"Due date [{task['due_date']}]: "
        ).strip()

        if new_due_date:

            try:
                datetime.strptime(new_due_date, "%d-%m-%Y")
                task["due_date"] = new_due_date

            except ValueError:
                print("Invalid date. Due date was not changed.")

        print("\nTask updated successfully!")

    except ValueError:
        print("Please enter a valid task number.")

    except Exception as e:
        print("Error:", e)

# ------------------------------------------------------------
# Function to search a task
# ------------------------------------------------------------
def search_task():

    if len(tasks) == 0:
        print("No tasks available.")
        return

    keyword = input("Enter search keyword: ").strip().lower()

    if keyword == "":
        print("Search keyword cannot be empty.")
        return

    found = False

    print("\n========== SEARCH RESULTS ==========")

    for i, task in enumerate(tasks, start=1):

        if (
            keyword in task["name"].lower()
            or keyword in task["category"].lower()
            or keyword in task["priority"].lower()
        ):

            status = "Completed" if task["completed"] else "Pending"

            print(
                f"{i}. {task['name']} "
                f"[{status}] "
                f"[{task['priority']}] "
                f"[{task['category']}]"
            )

            found = True

    if not found:
        print("No matching task.")

    print("=" * 35)

# ------------------------------------------------------------
# Function to delete a task
# ------------------------------------------------------------
def delete_task():

    if len(tasks) == 0:
        print("No tasks available.")
        return

    view_tasks()

    try:

        task_number = int(input("Enter task number to delete: "))
        if task_number < 1 or task_number > len(tasks):
            print("Invalid task number!")
            return

        confirm = input("Delete this task? (y/n): ").lower()

        if confirm == "y":
            deleted_task = tasks.pop(task_number - 1)

            print(f"Task '{deleted_task['name']}' deleted successfully!")

        else:
            print("Confirm with 'y' for YES and 'n' for NO")





    except ValueError:
        print("Please enter a valid number.")

    except Exception as e:
        print("Error:", e)
# ------------------------------------------------------------
# Function to add filter by status
# ------------------------------------------------------------
def filter_tasks():

    if len(tasks) == 0:
        print("No tasks available.")
        return

    print("\nFilter Tasks")
    print("1. Pending")
    print("2. Completed")
    print("3. High Priority")
    print("4. College")
    print("5. Work")
    print("6. Personal")

    choice = input("Enter choice: ")

    filtered_tasks = []

    for task in tasks:

        if choice == "1" and not task["completed"]:
            filtered_tasks.append(task)

        elif choice == "2" and task["completed"]:
            filtered_tasks.append(task)

        elif choice == "3" and task["priority"] == "High":
            filtered_tasks.append(task)

        elif choice == "4" and task["category"] == "College":
            filtered_tasks.append(task)

        elif choice == "5" and task["category"] == "Work":
            filtered_tasks.append(task)

        elif choice == "6" and task["category"] == "Personal":
            filtered_tasks.append(task)

    if len(filtered_tasks) == 0:
        print("No matching tasks.")
        return

    print("\n========== FILTERED TASKS ==========")

    for task in filtered_tasks:

        status = "Completed" if task["completed"] else "Pending"

        print(
            f"{task['name']} | "
            f"{status} | "
            f"{task['priority']} | "
            f"{task['category']}"
        )

# ------------------------------------------------------------
# Function to sort tasks
# ------------------------------------------------------------
def sort_tasks():

    if len(tasks) == 0:
        print("No tasks available.")
        return

    print("\nSort Tasks")
    print("1. Sort by Name")
    print("2. Sort by Priority")
    print("3. Sort by Due Date")
    print("4. Sort by Status")

    choice = input("Enter choice: ")

    if choice == "1":

        sorted_tasks = sorted(
            tasks,
            key=lambda task: task["name"].lower()
        )

    elif choice == "2":

        priority_order = {
            "High": 1,
            "Medium": 2,
            "Low": 3
        }

        sorted_tasks = sorted(
            tasks,
            key=lambda task: priority_order[task["priority"]]
        )

    elif choice == "3":

        sorted_tasks = sorted(
            tasks,
            key=lambda task: (
                datetime.strptime(
                    task["due_date"],
                    "%d-%m-%Y"
                )
                if task["due_date"]
                else datetime.max
            )
        )

    elif choice == "4":

        sorted_tasks = sorted(
            tasks,
            key=lambda task: task["completed"]
        )

    else:
        print("Invalid choice!")
        return

    print("\n========== SORTED TASKS ==========")

    for index, task in enumerate(sorted_tasks, start=1):

        status = "Completed" if task["completed"] else "Pending"

        due = task["due_date"] if task["due_date"] else "No deadline"

        print(
            f"{index}. {task['name']}\n"
            f"   Status   : {status}\n"
            f"   Priority : {task['priority']}\n"
            f"   Category : {task['category']}\n"
            f"   Due Date : {due}"
        )

        print("-" * 45)

    print("=" * 45)
# ------------------------------------------------------------
# Function to add overdue tasks
# ------------------------------------------------------------
def view_overdue_tasks():

    if len(tasks) == 0:
        print("No tasks available.")
        return

    today = datetime.today().date()

    found = False

    print("\n========== OVERDUE TASKS ==========")

    for index, task in enumerate(tasks, start=1):

        if task["completed"] or task["due_date"] == "":
            continue

        due_date = datetime.strptime(
            task["due_date"],
            "%d-%m-%Y"
        ).date()

        if due_date < today:

            print(
                f"{index}. {task['name']} "
                f"[Due: {task['due_date']}]"
            )

            found = True

    if not found:
        print("No overdue tasks.")

    print("=" * 35)

# ------------------------------------------------------------
# Function to add today's tasks
# ------------------------------------------------------------
def view_today_tasks():

    if len(tasks) == 0:
        print("No tasks available.")
        return

    today = datetime.today().date()

    found = False

    print("\n========== TODAY'S TASKS ==========")

    for index, task in enumerate(tasks, start=1):

        if task["due_date"] == "":
            continue

        due_date = datetime.strptime(
            task["due_date"],
            "%d-%m-%Y"
        ).date()

        if due_date == today:

            status = "Completed" if task["completed"] else "Pending"

            print(
                f"{index}. {task['name']} "
                f"[{status}]"
            )

            found = True

    if not found:
        print("No tasks due today.")

    print("=" * 35)

# ------------------------------------------------------------
# Function to display statistics
# ------------------------------------------------------------
def show_statistics():

    total = len(tasks)

    if total == 0:
        print("\nNo tasks available.")
        return

    completed = sum(
        1 for task in tasks
        if task["completed"]
    )

    pending = total - completed

    high_priority = sum(
        1 for task in tasks
        if task["priority"] == "High"
    )

    overdue = 0

    today = datetime.today().date()

    for task in tasks:

        if task["completed"] or task["due_date"] == "":
            continue

        due_date = datetime.strptime(
            task["due_date"],
            "%d-%m-%Y"
        ).date()

        if due_date < today:
            overdue += 1

    completion_rate = (completed / total) * 100

    print("\n========== TASK STATISTICS ==========")

    print(f"Total Tasks      : {total}")
    print(f"Completed        : {completed}")
    print(f"Pending          : {pending}")
    print(f"High Priority    : {high_priority}")
    print(f"Overdue          : {overdue}")
    print(f"Completion Rate  : {completion_rate:.1f}%")

    print("=" * 38)

# ------------------------------------------------------------
# Main Program
# ------------------------------------------------------------
def main():

    print("\nWelcome to Smart Task Manager!")

    while True:

        display_menu()

        try:

            choice = int(input("Enter your choice: "))

            if choice == 1:
                add_task()

            elif choice == 2:
                view_tasks()

            elif choice == 3:
                edit_task()

            elif choice == 4:
                mark_task_completed()

            elif choice == 5:
                search_task()

            elif choice == 6:
                filter_tasks()

            elif choice == 7:
                sort_tasks()

            elif choice == 8:
                view_today_tasks()

            elif choice == 9:
                view_overdue_tasks()

            elif choice == 10:
                show_statistics()

            elif choice == 11:
                delete_task()

            elif choice == 12:
                print("\nThank you for using Smart Task Manager.")
                print("Goodbye!")
                break

            else:
                print("Invalid choice! Please choose between 1 and 12.")

        except ValueError:
            print("Invalid input! Please enter a number.")

        except KeyboardInterrupt:
            print("\nProgram interrupted by user.")
            break

        except Exception as e:
            print("Unexpected Error:", e)

# ------------------------------------------------------------
# Program Entry Point
# ------------------------------------------------------------
if __name__ == "__main__":
    main()
