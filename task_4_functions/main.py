import math
import sys


sys.stdout.reconfigure(encoding="utf-8")
sys.stdin.reconfigure(encoding="utf-8")


def rectangle_area(width, height):
    return width * height


def factorial(number):
    result = 1
    for value in range(1, number + 1):
        result *= value
    return result


def is_prime(number):
    if number < 2:
        return False
    for divider in range(2, int(math.sqrt(number)) + 1):
        if number % divider == 0:
            return False
    return True


def calculate(a, b, operation):
    if operation == "+":
        return a + b
    if operation == "-":
        return a - b
    if operation == "*":
        return a * b
    if operation == "/":
        return a / b
    return None


def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


def greatest_common_divisor(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def average(numbers):
    if len(numbers) == 0:
        return 0
    return sum(numbers) / len(numbers)


def price_with_discount(price, discount=10):
    return price - price * discount / 100


def min_max(numbers):
    return min(numbers), max(numbers)


def is_good_password(password):
    has_digit = False
    has_letter = False
    for char in password:
        if char.isdigit():
            has_digit = True
        if char.isalpha():
            has_letter = True
    return len(password) >= 8 and has_digit and has_letter


def read_numbers():
    text = input("Введите числа через пробел: ").strip()
    if text == "":
        return []
    numbers = []
    for item in text.split():
        numbers.append(float(item))
    return numbers


def task_1():
    width = float(input("Ширина: "))
    height = float(input("Высота: "))
    print("Площадь прямоугольника:", rectangle_area(width, height))


def task_2():
    number = int(input("Введите целое число: "))
    print("Факториал:", factorial(number))


def task_3():
    number = int(input("Введите целое число: "))
    if is_prime(number):
        print("Число простое.")
    else:
        print("Число не простое.")


def task_4():
    a = float(input("Первое число: "))
    b = float(input("Второе число: "))
    operation = input("Операция (+, -, *, /): ")
    result = calculate(a, b, operation)
    if result is None:
        print("Неизвестная операция.")
    else:
        print("Результат:", result)


def task_5():
    celsius = float(input("Температура в Celsius: "))
    print("Температура в Fahrenheit:", celsius_to_fahrenheit(celsius))


def task_6():
    a = int(input("Первое число: "))
    b = int(input("Второе число: "))
    print("НОД:", greatest_common_divisor(a, b))


def task_7():
    numbers = read_numbers()
    print("Среднее значение:", round(average(numbers), 2))


def task_8():
    price = float(input("Цена товара: "))
    discount_text = input("Скидка в процентах (Enter = 10): ").strip()
    if discount_text == "":
        print("Цена со скидкой:", price_with_discount(price))
    else:
        print("Цена со скидкой:", price_with_discount(price, float(discount_text)))


def task_9():
    numbers = read_numbers()
    if len(numbers) == 0:
        print("Список пуст.")
        return
    minimum, maximum = min_max(numbers)
    print("Минимум:", minimum)
    print("Максимум:", maximum)


def task_10():
    password = input("Введите пароль: ")
    if is_good_password(password):
        print("Пароль надежный для учебного примера.")
    else:
        print("Пароль слабый: нужно минимум 8 символов, буквы и цифры.")


TASKS = {
    "1": ("Функция площади прямоугольника", task_1),
    "2": ("Факториал", task_2),
    "3": ("Проверка простого числа", task_3),
    "4": ("Калькулятор", task_4),
    "5": ("Перевод температуры", task_5),
    "6": ("Наибольший общий делитель", task_6),
    "7": ("Среднее значение списка", task_7),
    "8": ("Цена со скидкой", task_8),
    "9": ("Возврат минимума и максимума", task_9),
    "10": ("Проверка пароля", task_10),
}


def menu():
    while True:
        print("\nТема 4. Функции и модульная структура программы")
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
