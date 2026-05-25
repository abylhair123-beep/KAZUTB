import math
import sys


sys.stdout.reconfigure(encoding="utf-8")
sys.stdin.reconfigure(encoding="utf-8")


class Student:
    def __init__(self, name, group, grades):
        self.name = name
        self.group = group
        self.grades = grades

    def average_grade(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)


class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            return True
        return False


class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def info(self):
        return self.title + ", " + self.author + ", " + str(self.year)


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def show_books(self):
        for book in self.books:
            print(book.info())


class Car:
    def __init__(self, brand, fuel):
        self.brand = brand
        self.fuel = fuel

    def drive(self, distance):
        needed_fuel = distance * 0.1
        if needed_fuel <= self.fuel:
            self.fuel -= needed_fuel
            return True
        return False


class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def salary_with_bonus(self, percent):
        return self.salary + self.salary * percent / 100


class Product:
    def __init__(self, name, price, count):
        self.name = name
        self.price = price
        self.count = count

    def total_price(self):
        return self.price * self.count


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance_to(self, other):
        return math.sqrt((self.x - other.x) ** 2 + (self.y - other.y) ** 2)


class Pet:
    def __init__(self, name, animal_type):
        self.name = name
        self.animal_type = animal_type

    def describe(self):
        return self.name + " - " + self.animal_type


def task_1():
    student = Student("Алишер", "ПИ-101", [5, 4, 5])
    print("Студент:", student.name)
    print("Группа:", student.group)
    print("Средний балл:", round(student.average_grade(), 2))


def task_2():
    account = BankAccount("Мадина", 100000)
    account.deposit(50000)
    print("После пополнения:", account.balance)
    if account.withdraw(30000):
        print("После снятия:", account.balance)
    else:
        print("Недостаточно средств.")


def task_3():
    rectangle = Rectangle(5, 3)
    print("Площадь:", rectangle.area())
    print("Периметр:", rectangle.perimeter())


def task_4():
    book = Book("Python для начинающих", "Иван Петров", 2024)
    print("Книга:", book.info())


def task_5():
    library = Library()
    library.add_book(Book("Python", "Автор 1", 2023))
    library.add_book(Book("Алгоритмы", "Автор 2", 2022))
    print("Книги в библиотеке:")
    library.show_books()


def task_6():
    car = Car("Chevrolet", 20)
    distance = float(input("Сколько километров проехать: "))
    if car.drive(distance):
        print("Поездка выполнена. Остаток топлива:", round(car.fuel, 2))
    else:
        print("Недостаточно топлива.")


def task_7():
    employee = Employee("Саида", 3000000)
    bonus = float(input("Введите процент премии: "))
    print("Зарплата с премией:", employee.salary_with_bonus(bonus))


def task_8():
    product = Product("Ноутбук", 7500000, 2)
    print("Товар:", product.name)
    print("Общая стоимость:", product.total_price())


def task_9():
    first = Point(0, 0)
    second = Point(3, 4)
    print("Расстояние между точками:", first.distance_to(second))


def task_10():
    pets = [Pet("Барсик", "кот"), Pet("Рекс", "собака")]
    for pet in pets:
        print(pet.describe())


TASKS = {
    "1": ("Класс Student", task_1),
    "2": ("Класс BankAccount", task_2),
    "3": ("Класс Rectangle", task_3),
    "4": ("Класс Book", task_4),
    "5": ("Класс Library", task_5),
    "6": ("Класс Car", task_6),
    "7": ("Класс Employee", task_7),
    "8": ("Класс Product", task_8),
    "9": ("Класс Point", task_9),
    "10": ("Класс Pet", task_10),
}


def menu():
    while True:
        print("\nТема 7. Объектно-ориентированное программирование")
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
