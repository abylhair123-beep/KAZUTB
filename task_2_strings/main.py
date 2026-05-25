import string
import sys


sys.stdout.reconfigure(encoding="utf-8")
sys.stdin.reconfigure(encoding="utf-8")


def task_1():
    text = input("Введите текст: ")
    vowels_text = "аеёиоуыэюяaeiou"
    vowels = 0
    consonants = 0
    for char in text.lower():
        if char.isalpha():
            if char in vowels_text:
                vowels += 1
            else:
                consonants += 1
    print("Гласных:", vowels)
    print("Согласных:", consonants)


def task_2():
    text = input("Введите строку: ")
    print("Наоборот:", text[::-1])


def task_3():
    text = input("Введите строку: ").lower().replace(" ", "")
    if text == text[::-1]:
        print("Это палиндром.")
    else:
        print("Это не палиндром.")


def task_4():
    text = input("Введите предложение: ")
    words = text.split()
    print("Количество слов:", len(words))


def task_5():
    text = input("Введите предложение: ")
    words = text.split()
    if len(words) == 0:
        print("Слов нет.")
        return
    longest = words[0]
    for word in words:
        if len(word) > len(longest):
            longest = word
    print("Самое длинное слово:", longest)


def task_6():
    text = input("Введите имя и фамилию маленькими буквами: ")
    print("Красиво:", text.title())


def task_7():
    text = input("Введите текст с пунктуацией: ")
    result = ""
    for char in text:
        if char not in string.punctuation:
            result += char
    print("Без пунктуации:", result)


def task_8():
    text = input("Введите текст: ")
    counts = {}
    for char in text.lower():
        if char != " ":
            if char not in counts:
                counts[char] = 0
            counts[char] += 1
    print("Частота символов:")
    for char, count in counts.items():
        print(repr(char), "-", count)


def task_9():
    text = input("Введите текст: ")
    old_word = input("Какое слово заменить: ")
    new_word = input("На какое слово заменить: ")
    print("Результат:", text.replace(old_word, new_word))


def task_10():
    full_name = input("Введите ФИО: ")
    parts = full_name.split()
    initials = ""
    for part in parts:
        initials += part[0].upper() + "."
    print("Инициалы:", initials)


TASKS = {
    "1": ("Подсчет гласных и согласных", task_1),
    "2": ("Строка наоборот", task_2),
    "3": ("Проверка палиндрома", task_3),
    "4": ("Количество слов", task_4),
    "5": ("Самое длинное слово", task_5),
    "6": ("Форматирование имени", task_6),
    "7": ("Удаление пунктуации", task_7),
    "8": ("Частота символов", task_8),
    "9": ("Замена слова", task_9),
    "10": ("Инициалы", task_10),
}


def menu():
    while True:
        print("\nТема 2. Строки и обработка текста")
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
