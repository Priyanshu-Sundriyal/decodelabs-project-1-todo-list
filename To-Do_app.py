import json
import os
DATA_FILE = "tasks.json"

# PERSISTENCE: move data between volatile memory (RAM) and permanent storage

def load_tasks():
    """Read tasks from disk. Returns an empty list if no file exists yet."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        print("  ! Could not read saved tasks. Starting with an empty list.")
        return []


def save_tasks(tasks):
    """Write the full task list to disk."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2)


# PROCESS: logic that modifies the list

def next_id(tasks):
    """Auto-increment primary key: one higher than the largest existing id."""
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1


def add_task(tasks, title):
    """Create a task dictionary (a 'row') and append it to the list."""
    row = {"id": next_id(tasks), "title": title, "done": False}
    tasks.append(row)  # INSERT INTO tasks
    return row


def find_by_id(tasks, task_id):
    """Return the task with the given id, or None."""
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def toggle_done(tasks, task_id):
    """Flip a task between pending and completed."""
    task = find_by_id(tasks, task_id)
    if task is None:
        return None
    task["done"] = not task["done"]  # UPDATE tasks SET done = 
    return task


def delete_task(tasks, task_id):
    """Remove a task, then renumber the remaining tasks 1, 2, 3..."""
    task = find_by_id(tasks, task_id)
    if task is None:
        return None
    tasks.remove(task)  # DELETE FROM tasks WHERE id =
    for new_id, t in enumerate(tasks, start=1):
        t["id"] = new_id
    return task


def search_tasks(tasks, keyword):
    """Return every task whose title contains the keyword (case-insensitive)."""
    keyword = keyword.lower()
    return [t for t in tasks if keyword in t["title"].lower()]

# OUTPUT: display

def print_tasks(task_list, heading="YOUR TASKS"):
    """Print tasks using a loop."""
    print(f"\n=== {heading} ===")
    if not task_list:
        print("  (nothing here yet)")
        return
    for task in task_list:
        mark = "[x]" if task["done"] else "[ ]"
        print(f"  {task['id']:>3}. {mark} {task['title']}")
    done = sum(1 for t in task_list if t["done"])
    print(f"  -- {done}/{len(task_list)} completed --")


def print_menu():
    print("\n--------- TO-DO LIST ---------")
    print("  1. Add a task")
    print("  2. View all tasks")
    print("  3. Mark task done / undone")
    print("  4. Delete a task")
    print("  5. Search tasks")
    print("  6. Save & exit")
    print("------------------------------")

# INPUT: safe user-input helpers

def ask_for_id(prompt):
    """Ask for a task id; return an int, or None if input is not a number."""
    raw = input(prompt).strip()
    if not raw.isdigit():
        print("  ! Please enter a valid task number.")
        return None
    return int(raw)

# MAIN LOOP

def main():
    tasks = load_tasks()  # disk to memory
    print("Welcome to DecodeLabs To-Do List!")
    if tasks:
        print(f"Loaded {len(tasks)} saved task(s).")

    while True:
        print_menu()
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            title = input("Enter task: ").strip()
            if title:
                row = add_task(tasks, title)
                save_tasks(tasks)  # auto-save after every change
                print(f"  + Added task #{row['id']}: {row['title']}")
            else:
                print("  ! A task cannot be empty.")

        elif choice == "2":
            print_tasks(tasks)

        elif choice == "3":
            print_tasks(tasks)
            task_id = ask_for_id("Task number to toggle: ")
            if task_id is not None:
                task = toggle_done(tasks, task_id)
                if task:
                    save_tasks(tasks)
                    state = "completed" if task["done"] else "pending again"
                    print(f"  ~ Task #{task_id} marked {state}.")
                else:
                    print(f"  ! No task with number {task_id}.")

        elif choice == "4":
            print_tasks(tasks)
            task_id = ask_for_id("Task number to delete: ")
            if task_id is not None:
                task = delete_task(tasks, task_id)
                if task:
                    save_tasks(tasks)
                    print(f"  - Deleted: {task['title']}")
                else:
                    print(f"  ! No task with number {task_id}.")

        elif choice == "5":
            keyword = input("Search for: ").strip()
            if keyword:
                print_tasks(search_tasks(tasks, keyword), f"RESULTS FOR '{keyword}'")
            else:
                print("  ! Enter a keyword to search.")

        elif choice == "6":
            save_tasks(tasks)  # memory to disk
            print("Tasks saved. Goodbye!")
            break

        else:
            print("  ! Invalid option. Please choose 1-6.")

if __name__ == "__main__":
    main()
