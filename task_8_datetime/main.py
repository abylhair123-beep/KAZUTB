import datetime
import sys


sys.stdout.reconfigure(encoding="utf-8")
sys.stdin.reconfigure(encoding="utf-8")


WEEKDAYS = {
    0: "понедельник",
    1: "вторник",
    2: "среда",
    3: "четверг",
    4: "пятница",
    5: "суббота",
    6: "воскресенье",
}


def read_date(message):
    text = input(message + " (ДД.ММ.ГГГГ): ")
    return datetime.datetime.strptime(text, "%d.%m.%Y").date()


def task_1():
    today = datetime.date.today()
    print("Сегодня:", today.strftime("%d.%m.%Y"))


def task_2():
    today = datetime.date.today()
    new_year = datetime.date(today.year + 1, 1, 1)
    days_left = (new_year - today).days
    print("До Нового года осталось дней:", days_left)


def task_3():
    birth_date = read_date("Введите дату рождения")
    today = datetime.date.today()
    age = today.year - birth_date.year
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age -= 1
    print("Возраст:", age)


def task_4():
    first = read_date("Первая дата")
    second = read_date("Вторая дата")
    print("Разница в днях:", abs((second - first).days))


def task_5():
    start_date = read_date("Начальная дата")
    days = int(input("Сколько дней добавить: "))
    result = start_date + datetime.timedelta(days=days)
    print("Получится дата:", result.strftime("%d.%m.%Y"))


def task_6():
    date_value = read_date("Введите дату")
    print("День недели:", WEEKDAYS[date_value.weekday()])


def task_7():
    sales = [
        ("01.05.2026", 120000),
        ("02.05.2026", 90000),
        ("03.05.2026", 150000),
        ("04.05.2026", 110000),
    ]
    total = 0
    best_date = ""
    best_amount = 0
    for date_text, amount in sales:
        total += amount
        if amount > best_amount:
            best_amount = amount
            best_date = date_text
    print("Общая сумма продаж:", total)
    print("Лучший день:", best_date, "-", best_amount)


def task_8():
    temperatures = [
        ("20.05.2026", 29),
        ("21.05.2026", 31),
        ("22.05.2026", 28),
        ("23.05.2026", 30),
    ]
    total = 0
    for date_text, temp in temperatures:
        print(date_text + ":", temp)
        total += temp
    print("Средняя температура:", round(total / len(temperatures), 2))


def task_9():
    today = datetime.date.today()
    topics = ["списки", "строки", "словари", "функции", "файлы", "ООП", "повторение"]
    for i in range(7):
        day = today + datetime.timedelta(days=i)
        print(day.strftime("%d.%m.%Y") + ":", topics[i])


def task_10():
    start_text = input("Начальное время (ЧЧ:ММ): ")
    end_text = input("Конечное время (ЧЧ:ММ): ")
    start = datetime.datetime.strptime(start_text, "%H:%M")
    end = datetime.datetime.strptime(end_text, "%H:%M")
    difference = end - start
    if difference.days < 0:
        difference += datetime.timedelta(days=1)
    print("Разница во времени:", difference)


TASKS = {
    "1": ("Текущая дата", task_1),
    "2": ("Сколько дней до Нового года", task_2),
    "3": ("Расчет возраста", task_3),
    "4": ("Разница между датами", task_4),
    "5": ("Добавить дни к дате", task_5),
    "6": ("День недели", task_6),
    "7": ("Аналитика продаж по датам", task_7),
    "8": ("Средняя температура", task_8),
    "9": ("План учебы на 7 дней", task_9),
    "10": ("Разница между двумя временами", task_10),
}


def menu():
    while True:
        print("\nТема 8. Работа с датой, временем и простая аналитика")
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
