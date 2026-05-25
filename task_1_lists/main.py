import sys


sys.stdout.reconfigure(encoding="utf-8")
sys.stdin.reconfigure(encoding="utf-8")


def read_numbers():
    text = input("Введите числа через пробел: ").strip()
    if text == "":
        return []
    numbers = []
    for item in text.split():
        numbers.append(float(item))
    return numbers


def task_1():
    numbers = read_numbers()
    print("Сумма чисел:", sum(numbers))


def task_2():
    numbers = read_numbers()
    if len(numbers) == 0:
        print("Список пуст.")
        return
    print("Минимум:", min(numbers))
    print("Максимум:", max(numbers))


def task_3():
    numbers = read_numbers()
    even_numbers = []
    for number in numbers:
        if int(number) % 2 == 0:
            even_numbers.append(number)
    print("Четные числа:", even_numbers)


def task_4():
    grades = read_numbers()
    if len(grades) == 0:
        print("Оценок нет.")
        return
    print("Средний балл:", round(sum(grades) / len(grades), 2))


def task_5():
    numbers = read_numbers()
    unique_numbers = []
    for number in numbers:
        if number not in unique_numbers:
            unique_numbers.append(number)
    print("Без повторов:", unique_numbers)


def task_6():
    numbers = read_numbers()
    print("По возрастанию:", sorted(numbers))
    print("По убыванию:", sorted(numbers, reverse=True))


def task_7():
    person = ("Алишер", 19, "ПИ-101")
    name, age, group = person
    print("Кортеж:", person)
    print("Имя:", name)
    print("Возраст:", age)
    print("Группа:", group)


def task_8():
    numbers = read_numbers()
    positive = 0
    negative = 0
    zero = 0
    for number in numbers:
        if number > 0:
            positive += 1
        elif number < 0:
            negative += 1
        else:
            zero += 1
    print("Положительных:", positive)
    print("Отрицательных:", negative)
    print("Нулей:", zero)


def task_9():
    names = ["Анвар", "Мадина", "Саида"]
    grades = [5, 4, 5]
    pairs = []
    for i in range(len(names)):
        pairs.append((names[i], grades[i]))
    print("Студенты и оценки:", pairs)


def task_10():
    products = [("Хлеб", 3500, 2), ("Молоко", 9000, 1), ("Яблоки", 12000, 3)]
    total = 0
    for name, price, count in products:
        cost = price * count
        total += cost
        print(name + ":", cost, "сум")
    print("Итого:", total, "сум")


TASKS = {
    "1": ("Сумма чисел списка", task_1),
    "2": ("Минимум и максимум", task_2),
    "3": ("Вывод четных чисел", task_3),
    "4": ("Средний балл", task_4),
    "5": ("Удаление повторов", task_5),
    "6": ("Сортировка списка", task_6),
    "7": ("Распаковка кортежа", task_7),
    "8": ("Подсчет положительных, отрицательных и нулей", task_8),
    "9": ("Объединение списков в пары", task_9),
    "10": ("Стоимость покупок", task_10),
}


def menu():
    while True:
        print("\nТема 1. Списки, кортежи и базовая обработка данных")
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
