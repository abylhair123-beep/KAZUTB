import sys


sys.stdout.reconfigure(encoding="utf-8")
sys.stdin.reconfigure(encoding="utf-8")


def task_1():
    grades = {"Алишер": [5, 4, 5], "Мадина": [4, 4, 5], "Саида": [5, 5, 5]}
    for name, marks in grades.items():
        average = sum(marks) / len(marks)
        print(name + ":", round(average, 2))


def task_2():
    text = input("Введите текст: ").lower()
    words = text.split()
    counts = {}
    for word in words:
        if word not in counts:
            counts[word] = 0
        counts[word] += 1
    print("Частота слов:")
    for word, count in counts.items():
        print(word, "-", count)


def task_3():
    phonebook = {}
    for i in range(3):
        name = input("Имя: ")
        phone = input("Телефон: ")
        phonebook[name] = phone
    print("Телефонная книга:")
    for name, phone in phonebook.items():
        print(name + ":", phone)


def task_4():
    items = input("Введите элементы через пробел: ").split()
    unique_items = set(items)
    print("Уникальные элементы:", unique_items)


def task_5():
    first = set(input("Первый список слов: ").split())
    second = set(input("Второй список слов: ").split())
    print("Общие слова:", first & second)


def task_6():
    countries = {"Узбекистан": "Ташкент", "Казахстан": "Астана", "Кыргызстан": "Бишкек"}
    capitals = {}
    for country, capital in countries.items():
        capitals[capital] = country
    print("Исходный словарь:", countries)
    print("Перевернутый словарь:", capitals)


def task_7():
    text = input("Введите строку: ").lower()
    counts = {}
    for char in text:
        if char != " ":
            if char not in counts:
                counts[char] = 0
            counts[char] += 1
    print("Частота букв:")
    for char, count in counts.items():
        print(char, "-", count)


def task_8():
    prices = {"ручка": 3000, "тетрадь": 5000, "карандаш": 2000}
    counts = {"ручка": 4, "тетрадь": 3, "карандаш": 2}
    total = 0
    for product in prices:
        cost = prices[product] * counts[product]
        total += cost
        print(product + ":", cost)
    print("Итого:", total)


def task_9():
    first = set(input("Первое множество: ").split())
    second = set(input("Второе множество: ").split())
    print("Объединение:", first | second)
    print("Пересечение:", first & second)
    print("Разность первого и второго:", first - second)


def task_10():
    inventory = {"яблоки": 10, "бананы": 5, "апельсины": 8}
    print("Склад:", inventory)
    product = input("Какой товар продали: ").lower()
    count = int(input("Сколько продали: "))
    if product in inventory:
        inventory[product] -= count
        if inventory[product] < 0:
            inventory[product] = 0
    else:
        print("Такого товара нет.")
    print("Остаток:", inventory)


TASKS = {
    "1": ("Средний балл студентов", task_1),
    "2": ("Частота слов", task_2),
    "3": ("Телефонная книга", task_3),
    "4": ("Уникальные элементы", task_4),
    "5": ("Общие элементы двух множеств", task_5),
    "6": ("Переворот словаря", task_6),
    "7": ("Частота букв", task_7),
    "8": ("Итоговая стоимость товаров", task_8),
    "9": ("Операции над множествами", task_9),
    "10": ("Обновление склада", task_10),
}


def menu():
    while True:
        print("\nТема 3. Словари и множества")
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
