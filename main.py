import os
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.stdin.reconfigure(encoding="utf-8")


THEMES = {
    "1": ("Списки, кортежи и базовая обработка данных", "task_1_lists"),
    "2": ("Строки и обработка текста", "task_2_strings"),
    "3": ("Словари и множества", "task_3_dicts_sets"),
    "4": ("Функции и модульная структура программы", "task_4_functions"),
    "5": ("Работа с файлами TXT и CSV", "task_5_files"),
    "6": ("Исключения и проверка пользовательского ввода", "task_6_exceptions"),
    "7": ("Объектно-ориентированное программирование", "task_7_oop"),
    "8": ("Работа с датой, временем и простая аналитика", "task_8_datetime"),
    "9": ("Мини-проект: учет студентов", "task_9_mini_project"),
}


def show_menu():
    print("\nГлавное меню")
    print("-" * 40)
    for number, theme in THEMES.items():
        print(number + ". " + theme[0])
    print("0. Выйти")


def run_theme(number):
    theme = THEMES.get(number)
    if theme is None:
        print("Такой темы нет.")
        return

    base_dir = os.path.dirname(os.path.abspath(__file__))
    theme_dir = os.path.join(base_dir, theme[1])
    theme_main = os.path.join(theme_dir, "main.py")

    if not os.path.exists(theme_main):
        print("Файл темы не найден:", theme_main)
        return

    subprocess.run([sys.executable, theme_main], cwd=theme_dir)


def main():
    while True:
        show_menu()
        choice = input("Выберите тему: ").strip()
        if choice == "0":
            print("Работа завершена.")
            break
        run_theme(choice)


if __name__ == "__main__":
    main()
