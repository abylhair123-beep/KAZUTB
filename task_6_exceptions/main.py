import datetime
import sys


sys.stdout.reconfigure(encoding="utf-8")
sys.stdin.reconfigure(encoding="utf-8")


def task_1():
    try:
        number = int(input("Введите целое число: "))
        print("Вы ввели:", number)
    except ValueError:
        print("Ошибка: нужно вводить только целое число.")


def task_2():
    try:
        a = float(input("Первое число: "))
        b = float(input("Второе число: "))
        print("Результат деления:", a / b)
    except ValueError:
        print("Ошибка: нужно вводить числа.")
    except ZeroDivisionError:
        print("Ошибка: на ноль делить нельзя.")


def task_3():
    names = ["Алишер", "Мадина", "Саида"]
    try:
        index = int(input("Введите индекс студента: "))
        print("Студент:", names[index])
    except ValueError:
        print("Ошибка: индекс должен быть числом.")
    except IndexError:
        print("Ошибка: такого индекса нет.")


def task_4():
    try:
        grade = int(input("Введите оценку от 1 до 5: "))
        if grade < 1 or grade > 5:
            raise ValueError("Оценка вне диапазона.")
        print("Оценка принята:", grade)
    except ValueError as error:
        print("Ошибка:", error)


def task_5():
    text = input("Введите оценки через пробел: ")
    try:
        grades = []
        for item in text.split():
            grades.append(int(item))
        print("Средний балл:", sum(grades) / len(grades))
    except ValueError:
        print("Ошибка: все оценки должны быть числами.")
    except ZeroDivisionError:
        print("Ошибка: список оценок пуст.")


def task_6():
    filename = "example.txt"
    try:
        with open(filename, "r", encoding="utf-8") as file:
            print(file.read())
    except FileNotFoundError:
        with open(filename, "w", encoding="utf-8") as file:
            file.write("Файл был создан автоматически.\n")
        print("Файла не было, поэтому программа создала его автоматически.")


def task_7():
    text = input("Введите дату в формате ДД.ММ.ГГГГ: ")
    try:
        date_value = datetime.datetime.strptime(text, "%d.%m.%Y")
        print("Дата корректна:", date_value.date())
    except ValueError:
        print("Ошибка: дата должна быть в формате ДД.ММ.ГГГГ.")


def task_8():
    try:
        age = int(input("Введите возраст: "))
        if age < 0:
            raise ValueError("Возраст не может быть отрицательным.")
        if age < 16:
            raise ValueError("Для регистрации нужно быть старше 16 лет.")
        print("Регистрация разрешена.")
    except ValueError as error:
        print("Ошибка:", error)


def task_9():
    while True:
        try:
            number = int(input("Введите целое число: "))
            print("Спасибо, число принято:", number)
            break
        except ValueError:
            print("Попробуйте еще раз.")


def task_10():
    try:
        a = float(input("Первое число: "))
        operation = input("Операция (+, -, *, /): ")
        b = float(input("Второе число: "))

        if operation == "+":
            result = a + b
        elif operation == "-":
            result = a - b
        elif operation == "*":
            result = a * b
        elif operation == "/":
            result = a / b
        else:
            raise ValueError("Неизвестная операция.")

        print("Результат:", result)
    except ValueError as error:
        print("Ошибка:", error)
    except ZeroDivisionError:
        print("Ошибка: деление на ноль.")


TASKS = {
    "1": ("Безопасный ввод целого числа", task_1),
    "2": ("Деление с обработкой ошибок", task_2),
    "3": ("Проверка индекса списка", task_3),
    "4": ("Проверка оценки", task_4),
    "5": ("Преобразование списка оценок", task_5),
    "6": ("Обработка отсутствующего файла", task_6),
    "7": ("Проверка формата даты", task_7),
    "8": ("Проверка возраста", task_8),
    "9": ("Повтор ввода до успеха", task_9),
    "10": ("Безопасный калькулятор", task_10),
}


def menu():
    while True:
        print("\nТема 6. Исключения и проверка пользовательского ввода")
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
