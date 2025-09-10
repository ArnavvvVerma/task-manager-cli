import json
import os
from typing import List, Dict
from datetime import datetime

# File to store tasks
TASKS_FILE = "tasks.json"


def load_tasks() -> List[Dict]:
    """Load tasks from JSON file."""
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, "r") as f:
        return json.load(f)


def save_tasks(tasks: List[Dict]) -> None:
    """Save tasks to JSON file."""
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def add_task(description: str) -> None:
    """Add a new task."""
    tasks = load_tasks()
    tasks.append({
        "description": description,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "done": False
    })
    save_tasks(tasks)
    print(f"✅ Task added: {description}")


def list_tasks() -> None:
    """List all tasks."""
    tasks = load_tasks()
    if not tasks:
        print("🌱 No tasks yet. Add one using 'python tasks.py add \"Task description\"'")
        return
    print("\n📋 Your Tasks:")
    for i, task in enumerate(tasks, start=1):
        status = "✔️" if task["done"] else "❌"
        print(f"{i}. {task['description']} ({task['created_at']}) [{status}]")


def complete_task(index: int) -> None:
    """Mark a task as complete."""
    tasks = load_tasks()
    if 0 <= index < len(tasks):
        tasks[index]["done"] = True
        save_tasks(tasks)
        print(f"🎉 Task completed: {tasks[index]['description']}")
    else:
        print("⚠️ Invalid task number.")


def main() -> None:
    """CLI entry point."""
    import argparse

    parser = argparse.ArgumentParser(description="✨ Task Manager CLI ✨")
    subparsers = parser.add_subparsers(dest="command")

    # Add task
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("description", type=str, help="Task description")

    # List tasks
    subparsers.add_parser("list", help="List all tasks")

    # Complete task
    complete_parser = subparsers.add_parser("done", help="Mark a task as done")
    complete_parser.add_argument("index", type=int, help="Task number")

    args = parser.parse_args()

    if args.command == "add":
        add_task(args.description)
    elif args.command == "list":
        list_tasks()
    elif args.command == "done":
        complete_task(args.index - 1)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
