import FreeSimpleGUI as sg
import functions


def format_tasks(tasks: list[dict]) -> list[str]:
    """Форматує список словників у зручний для відображення список рядків."""
    return [
        f"{i}. {'[+]' if task['done'] else '[ ]'} {task['text']}"
        for i, task in enumerate(tasks, start=1)
    ]


def get_selected_index(values: dict) -> int:
    """Отримує порядковий номер (починаючи з 1) вибраного елемента зі списку."""
    selected = values["-TASK_LIST-"]
    if not selected:
        raise ValueError("Спочатку виберіть завдання зі списку!")
    # Рядок має вигляд "1. [ ] Текст", тому беремо число до першої крапки
    task_str = selected[0]
    return int(task_str.split(".", 1)[0])


def main():
    sg.theme("SystemDefault")

    # Завантажуємо початковий список завдань
    initial_tasks = format_tasks(functions.load_tasks())

    layout = [
        [sg.Text("Введіть завдання:", font=("Arial", 11))],
        [
            sg.InputText(key="-INPUT-", size=(42, 1), font=("Arial", 11)),
            sg.Button("Додати", key="-ADD-", size=(10, 1)),
            sg.Button("Редагувати", key="-EDIT-", size=(10, 1)),
        ],
        [
            sg.Listbox(
                values=initial_tasks,
                key="-TASK_LIST-",
                size=(65, 15),
                font=("Consolas", 11),
                enable_events=True,
            )
        ],
        [
            sg.Button("Виконано [+]", key="-DONE-", button_color=("white", "green"), size=(14, 1)),
            sg.Button("Видалити", key="-DELETE-", button_color=("white", "firebrick"), size=(12, 1)),
            sg.Push(),
            sg.Button("Вихід", key="-EXIT-", size=(10, 1)),
        ],
    ]

    window = sg.Window("TaskHub GUI", layout, finalize=True)

    while True:
        event, values = window.read()

        if event in (sg.WIN_CLOSED, "-EXIT-"):
            break

        try:
            # Коли клікаємо на завдання у списку — підставляємо його текст у поле вводу для зручного редагування
            if event == "-TASK_LIST-":
                if values["-TASK_LIST-"]:
                    selected_str = values["-TASK_LIST-"][0]
                    # Відрізаємо "1. [ ] " (залишаємо чистий текст завдання)
                    clean_text = selected_str.split("] ", 1)[1]
                    window["-INPUT-"].update(clean_text)

            elif event == "-ADD-":
                text = values["-INPUT-"]
                functions.add_task(text)
                window["-INPUT-"].update("")
                window["-TASK_LIST-"].update(format_tasks(functions.load_tasks()))

            elif event == "-EDIT-":
                task_id = get_selected_index(values)
                new_text = values["-INPUT-"]
                functions.edit_task(task_id, new_text)
                window["-INPUT-"].update("")
                window["-TASK_LIST-"].update(format_tasks(functions.load_tasks()))

            elif event == "-DONE-":
                task_id = get_selected_index(values)
                functions.mark_done(task_id)
                window["-INPUT-"].update("")
                window["-TASK_LIST-"].update(format_tasks(functions.load_tasks()))

            elif event == "-DELETE-":
                task_id = get_selected_index(values)
                functions.delete_task(task_id)
                window["-INPUT-"].update("")
                window["-TASK_LIST-"].update(format_tasks(functions.load_tasks()))

        except (ValueError, IndexError) as e:
            sg.popup_error(str(e), title="Помилка")

    window.close()


if __name__ == "__main__":
    main()