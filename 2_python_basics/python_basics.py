from datetime import datetime
import keyword
from random import randint


print("1. Типи даних")
a = "змінна з текстом"
a1 = "a"
b = 1
b1 = 1.1
c = ["a", 1, 1.25, "Слово", a]
d = {"a": "Слово", "b": 1, a: b}
e = ("a", a)
f = {"ss", a}
print("str:", a, type(a).__name__)
print("int:", b, type(b).__name__)
print("float:", b1, type(b1).__name__)
print("list:", c)
print("dict:", d)
print("tuple:", e)
print("set:", f)


print("\n2. Вбудовані константи та зарезервовані слова")
print("True:", True)
print("None:", None)
print("NotImplemented:", NotImplemented)
print("Кількість зарезервованих слів:", len(keyword.kwlist))
print("Перші 12 ключових слів:", ", ".join(keyword.kwlist[:12]))


print("\n3. Вбудовані функції")
print("abs(-12.5):", abs(-12.5))
print("len('Python'):", len("Python"))
print("round(3.14159, 2):", round(3.14159, 2))
print("sum([2, 4, 6]):", sum([2, 4, 6]))


print("\n4. Цикли")
letters = ["a", "b", "c"]
for i in range(len(letters)):
    print(f"На позиції {i} знаходиться буква {letters[i]}")

print("Парні числа від 2 до 10:", [number for number in range(2, 11) if number % 2 == 0])


print("\n5. Розгалуження")
value = randint(0, 1)
if value:
    print(f"Значення value = {value}: умова істинна")
else:
    print(f"Значення value = {value}: умова хибна")

score = 85
if score >= 90:
    grade = "відмінно"
elif score >= 75:
    grade = "добре"
else:
    grade = "потрібне повторення"
print("Оцінка студента:", grade)


print("\n6. Обробка винятків")
try:
    result = 10 / 0
except ZeroDivisionError as error:
    print("Перехоплена помилка:", error)
finally:
    print("Блок finally завжди виконується")


print("\n7. Контекстний менеджер")
from pathlib import Path

readme_path = Path(__file__).with_name("README.md")
if readme_path.exists():
    with readme_path.open("r", encoding="utf-8") as report:
        for number, line in enumerate(report, start=1):
            if number <= 3:
                print(f"Рядок {number}: {line.rstrip()}")
else:
    print("README.md пока не створено")


print("\n8. Лямбда-функції")
create_student = lambda name, age: f"Студент {name}, вік {age} років"
square = lambda number: number * number
print(create_student("Максим", 18))
print("Квадрат числа 7:", square(7))


print("\n9. Приклад Copilot для Jupyter: обробка списку")
scores = [78, 92, 64, 88, 73]
average = sum(scores) / len(scores)
passed = [score for score in scores if score >= 75]
print("Середній бал:", round(average, 2))
print("Бали вище або рівні 75:", passed)
print("Створено:", datetime.now())
