import csv
import os
import sys


sys.stdout.reconfigure(encoding="utf-8")
sys.stdin.reconfigure(encoding="utf-8")


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, "students.csv")
students = []


def ensure_csv_file():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", encoding="utf-8", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["name", "group", "grades"])


def parse_grades(text):
    grades = []
    text = text.replace(",", " ")
    for item in text.split():
        grades.append(int(item))
    return grades


def grades_to_text(grades):
    result = []
    for grade in grades:
        result.append(str(grade))
    return ";".join(result)


def average_grade(student):
    if len(student["grades"]) == 0:
        return 0
    return sum(student["grades"]) / len(student["grades"])


def load_students_from_csv():
    ensure_csv_file()
    loaded_students = []
    with open(CSV_FILE, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            grades = []
            if row["grades"].strip() != "":
                for item in row["grades"].split(";"):
                    grades.append(int(item))
            loaded_students.append({
                "name": row["name"],
                "group": row["group"],
                "grades": grades,
            })
    return loaded_students


def save_students_to_csv():
    ensure_csv_file()
    with open(CSV_FILE, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["name", "group", "grades"])
        for student in students:
            writer.writerow([student["name"], student["group"], grades_to_text(student["grades"])])


def show_student(student):
    print("Имя:", student["name"])
    print("Группа:", student["group"])
    print("Оценки:", student["grades"])
    print("Средний балл:", round(average_grade(student), 2))
    print("-" * 30)


def find_student_indexes(name):
    indexes = []
    for i in range(len(students)):
        if name.lower() in students[i]["name"].lower():
            indexes.append(i)
    return indexes


def task_1():
    name = input("Имя студента: ")
    group = input("Группа: ")
    grades_text = input("Оценки через пробел или запятую: ")
    grades = parse_grades(grades_text)
    students.append({"name": name, "group": group, "grades": grades})
    print("Студент добавлен.")


def task_2():
    if len(students) == 0:
        print("Список студентов пуст.")
        return
    for student in students:
        show_student(student)


def task_3():
    name = input("Введите имя или часть имени: ")
    indexes = find_student_indexes(name)
    if len(indexes) == 0:
        print("Студент не найден.")
        return
    for index in indexes:
        show_student(students[index])


def task_4():
    name = input("Введите имя студента для удаления: ")
    indexes = find_student_indexes(name)
    if len(indexes) == 0:
        print("Студент не найден.")
        return
    for index in reversed(indexes):
        deleted = students.pop(index)
        print("Удален студент:", deleted["name"])


def task_5():
    save_students_to_csv()
    print("Данные сохранены в CSV:", CSV_FILE)


def task_6():
    global students
    students = load_students_from_csv()
    print("Данные загружены из CSV. Количество студентов:", len(students))


def task_7():
    name = input("Введите имя студента: ")
    indexes = find_student_indexes(name)
    if len(indexes) == 0:
        print("Студент не найден.")
        return
    for index in indexes:
        student = students[index]
        print(student["name"] + ":", round(average_grade(student), 2))


def task_8():
    name = input("Введите имя студента: ")
    indexes = find_student_indexes(name)
    if len(indexes) == 0:
        print("Студент не найден.")
        return
    grade = int(input("Введите новую оценку: "))
    for index in indexes:
        students[index]["grades"].append(grade)
        print("Оценка добавлена студенту:", students[index]["name"])


def task_9():
    limit = float(input("Минимальный средний балл: "))
    found = False
    for student in students:
        if average_grade(student) >= limit:
            show_student(student)
            found = True
    if not found:
        print("Подходящих студентов нет.")


def task_10():
    if len(students) == 0:
        print("Список студентов пуст.")
        return
    groups = {}
    for student in students:
        group = student["group"]
        if group not in groups:
            groups[group] = {"sum": 0, "count": 0}
        for grade in student["grades"]:
            groups[group]["sum"] += grade
            groups[group]["count"] += 1
    print("Средний балл по группам:")
    for group, data in groups.items():
        if data["count"] == 0:
            average = 0
        else:
            average = data["sum"] / data["count"]
        print(group + ":", round(average, 2))


TASKS = {
    "1": ("Добавить студента", task_1),
    "2": ("Показать всех студентов", task_2),
    "3": ("Найти студента", task_3),
    "4": ("Удалить студента", task_4),
    "5": ("Сохранить в CSV", task_5),
    "6": ("Загрузить из CSV", task_6),
    "7": ("Показать средний балл студента", task_7),
    "8": ("Добавить оценку студенту", task_8),
    "9": ("Показать студентов выше среднего балла", task_9),
    "10": ("Аналитика по группам", task_10),
}


def menu():
    global students
    ensure_csv_file()
    students = load_students_from_csv()
    while True:
        print("\nТема 9. Мини-проект: учет студентов")
        for number, task in TASKS.items():
            print(number + ". " + task[0])
        print("0. Вернуться в главное меню")
        choice = input("Выберите действие: ").strip()
        if choice == "0":
            break
        task = TASKS.get(choice)
        if task is None:
            print("Такого действия нет.")
        else:
            task[1]()


if __name__ == "__main__":
    menu()
