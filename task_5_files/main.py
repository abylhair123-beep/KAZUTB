import csv
import os
import sys


sys.stdout.reconfigure(encoding="utf-8")
sys.stdin.reconfigure(encoding="utf-8")


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
NOTES_FILE = os.path.join(DATA_DIR, "notes.txt")
NUMBERS_FILE = os.path.join(DATA_DIR, "numbers.txt")
STUDENTS_FILE = os.path.join(DATA_DIR, "students.csv")
PRODUCTS_FILE = os.path.join(DATA_DIR, "products.csv")
COPY_FILE = os.path.join(DATA_DIR, "notes_copy.txt")


def ensure_files():
    os.makedirs(DATA_DIR, exist_ok=True)

    if not os.path.exists(NOTES_FILE):
        with open(NOTES_FILE, "w", encoding="utf-8") as file:
            file.write("Python - простой язык программирования.\n")
            file.write("Файлы помогают сохранять данные.\n")

    if not os.path.exists(NUMBERS_FILE):
        with open(NUMBERS_FILE, "w", encoding="utf-8") as file:
            file.write("10\n20\n30\n40\n50\n")

    if not os.path.exists(STUDENTS_FILE):
        with open(STUDENTS_FILE, "w", encoding="utf-8", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["name", "group", "grade"])
            writer.writerow(["Алишер", "ПИ-101", "5"])
            writer.writerow(["Мадина", "ПИ-101", "4"])

    if not os.path.exists(PRODUCTS_FILE):
        with open(PRODUCTS_FILE, "w", encoding="utf-8", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["name", "price", "count"])
            writer.writerow(["Хлеб", "3500", "2"])
            writer.writerow(["Молоко", "9000", "1"])
            writer.writerow(["Яблоки", "12000", "3"])


def task_1():
    ensure_files()
    with open(NOTES_FILE, "r", encoding="utf-8") as file:
        print(file.read())


def task_2():
    ensure_files()
    note = input("Введите новую заметку: ")
    with open(NOTES_FILE, "a", encoding="utf-8") as file:
        file.write(note + "\n")
    print("Заметка добавлена.")


def task_3():
    ensure_files()
    with open(NOTES_FILE, "r", encoding="utf-8") as file:
        text = file.read()
    lines = text.splitlines()
    words = text.split()
    print("Строк:", len(lines))
    print("Слов:", len(words))
    print("Символов:", len(text))


def task_4():
    ensure_files()
    numbers = []
    with open(NUMBERS_FILE, "r", encoding="utf-8") as file:
        for line in file:
            numbers.append(float(line.strip()))
    print("Числа:", numbers)
    print("Сумма:", sum(numbers))
    print("Среднее:", sum(numbers) / len(numbers))


def task_5():
    ensure_files()
    text = input("Введите числа через пробел: ")
    with open(NUMBERS_FILE, "w", encoding="utf-8") as file:
        for item in text.split():
            file.write(item + "\n")
    print("Числа сохранены в файл.")


def task_6():
    ensure_files()
    with open(NOTES_FILE, "r", encoding="utf-8") as source:
        text = source.read()
    with open(COPY_FILE, "w", encoding="utf-8") as target:
        target.write(text)
    print("Файл скопирован:", COPY_FILE)


def task_7():
    ensure_files()
    word = input("Введите слово для поиска: ").lower()
    found = False
    with open(NOTES_FILE, "r", encoding="utf-8") as file:
        for number, line in enumerate(file, start=1):
            if word in line.lower():
                print("Строка", number, ":", line.strip())
                found = True
    if not found:
        print("Слово не найдено.")


def task_8():
    ensure_files()
    with open(STUDENTS_FILE, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            print(row["name"], "-", row["group"], "-", row["grade"])


def task_9():
    ensure_files()
    name = input("Имя студента: ")
    group = input("Группа: ")
    grade = input("Оценка: ")
    with open(STUDENTS_FILE, "a", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, group, grade])
    print("Студент добавлен в CSV.")


def task_10():
    ensure_files()
    total = 0
    with open(PRODUCTS_FILE, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            cost = float(row["price"]) * int(row["count"])
            total += cost
            print(row["name"] + ":", cost)
    print("Итого:", total)


TASKS = {
    "1": ("Прочитать TXT-файл", task_1),
    "2": ("Добавить строку в TXT-файл", task_2),
    "3": ("Посчитать строки, слова и символы", task_3),
    "4": ("Прочитать числа из файла", task_4),
    "5": ("Записать числа в файл", task_5),
    "6": ("Скопировать TXT-файл", task_6),
    "7": ("Найти слово в TXT-файле", task_7),
    "8": ("Прочитать CSV со студентами", task_8),
    "9": ("Добавить студента в CSV", task_9),
    "10": ("Посчитать стоимость товаров из CSV", task_10),
}


def menu():
    ensure_files()
    while True:
        print("\nТема 5. Работа с файлами TXT и CSV")
        for number, task in TASKS.items():
            print(number + ". " + task[0])
        print("0. Вернуться в главное меню")
        choice = input("Выберите задание: ").strip()
        if choice == "0":
            break
        task = TASKS.get(choice)
        if task is None:
            print("Такого задания нет.")
        else:
            task[1]()


if __name__ == "__main__":
    menu()
