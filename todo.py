#!/usr/bin/env python3
"""A tiny command-line to-do list. Tasks are saved in tasks.json."""
import json
import sys
from pathlib import Path

DB = Path(__file__).with_name("tasks.json")


def load():
    return json.loads(DB.read_text()) if DB.exists() else []


def save(tasks):
    DB.write_text(json.dumps(tasks, indent=2, ensure_ascii=False))


def main(argv):
    tasks = load()
    cmd = argv[0] if argv else "list"

    if cmd == "add" and len(argv) > 1:
        tasks.append({"title": " ".join(argv[1:]), "done": False})
        save(tasks)
        print("Added.")
    elif cmd == "done" and len(argv) > 1:
        i = int(argv[1]) - 1
        tasks[i]["done"] = True
        save(tasks)
        print("Marked as done.")
    elif cmd == "remove" and len(argv) > 1:
        removed = tasks.pop(int(argv[1]) - 1)
        save(tasks)
        print(f"Removed: {removed['title']}")
    elif cmd == "clear":
        tasks = [t for t in tasks if not t["done"]]
        save(tasks)
        print("Removed finished tasks.")
    elif cmd == "list":
        if not tasks:
            print("No tasks yet.")
        for n, t in enumerate(tasks, 1):
            print(f"{n}. [{'x' if t['done'] else ' '}] {t['title']}")
    else:
        print("Usage: python todo.py [list | add <task> | done <n> | remove <n> | clear]")


if __name__ == "__main__":
    main(sys.argv[1:])
