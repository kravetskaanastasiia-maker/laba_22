import json
import os

FOLDER = "data"
FILEPATH = os.path.join(FOLDER, "tasks.json")


def load_tasks() -> list[dict]:
    """Завантажує список завдань з JSON-файлу."""
    if not os.path.exists(FILEPATH):
        return []
    try:
        with open(FILEPATH, "r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []


def save_tasks(tasks: list[dict]) -> None:
    """Зберігає список завдань у JSON-файл."""
    os.makedirs(FOLDER, exist_ok=True)
    with open(FILEPATH, "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=4)


def add_task(text: str) -> None:
    """Додає нове завдання у список."""
    clean_text = text.strip()
    if not clean_text:
        raise ValueError("Текст завдання не може бути порожнім.")

    tasks = load_tasks()
    tasks.append({"text": clean_text, "done": False})
    save_tasks(tasks)


def edit_task(task_id: int, new_text: str) -> None:
    """Змінює текст існуючого завдання за його номером."""
    tasks = load_tasks()
    if task_id < 1 or task_id > len(tasks):
        raise IndexError(f"Завдання №{task_id} не існує.")

    clean_text = new_text.strip()
    if not clean_text:
        raise ValueError("Новий текст завдання не може бути порожнім.")

    tasks[task_id - 1]["text"] = clean_text
    save_tasks(tasks)


def mark_done(task_id: int) -> None:
    """Позначає завдання як виконане."""
    tasks = load_tasks()
    if task_id < 1 or task_id > len(tasks):
        raise IndexError(f"Завдання №{task_id} не існує.")

    tasks[task_id - 1]["done"] = True
    save_tasks(tasks)


def delete_task(task_id: int) -> None:
    """Видаляє завдання зі списку."""
    tasks = load_tasks()
    if task_id < 1 or task_id > len(tasks):
        raise IndexError(f"Завдання №{task_id} не існує.")

    tasks.pop(task_id - 1)
    save_tasks(tasks)