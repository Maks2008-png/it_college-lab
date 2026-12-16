# Звіт до роботи

## Тема
Знайомство з об'єктно-орієнтованим програмуванням у Python

### Мета роботи
Навчитися використовувати основні принципи ООП, розглянути конструкцію побудови класу, створення об'єктів та роботу з атрибутами, властивостями і методами.

**Виконав:** студент групи КН-230 Прокопчук Максим.

**Посилання на роботу:** [Maks2008-png/it_college-lab/3_python_oop](https://github.com/Maks2008-png/it_college-lab/tree/main/3_python_oop)

## Виконання роботи

### Створені файли

- [oop_first_class.py](oop_first_class.py) - повна реалізація класу та приклади його використання.
- [oop_first_class.ipynb](oop_first_class.ipynb) - приклади з лекцій у Jupyter Notebook.
- [users.txt](users.txt) - файл із записами, створений методом `save_to_file()`.
- [pictures](pictures/) - папка для скриншотів виконання роботи.

### 1. Створення першого класу

Створено клас `MyName`, який демонструє змінну класу `total_names`, змінні екземпляра `name`, `domain` і `my_id`, а також властивості та методи.

Основні елементи класу:

```python
class MyName:
    total_names = 0

    def __init__(self, name=None, domain="itcollege.lviv.ua") -> None:
        if name is not None and not name.isalpha():
            raise ValueError("Ім'я може містити лише літери!")

        name = "Anonymous" if name is None else name
        self.name = name.capitalize()
        self.domain = domain
        MyName.total_names += 1
        self.my_id = MyName.total_names
```

Програму модифіковано: до кортежу додано власне ім'я `Maksym`. Також у конструкторі додано автоматичне перетворення першої літери на велику.

### 2. Атрибути та властивості

Метод-атрибут `whoami` повертає рядок із іменем, а властивість `my_email` створює email на основі імені:

```python
@property
def whoami(self) -> str:
    return f"My name is {self.name}"

@property
def my_email(self) -> str:
    return self.create_email()
```

Для нової властивості `full_name` використано формат:

```python
@property
def full_name(self) -> str:
    return f"User #{self.my_id}: {self.name} ({self.my_email})"
```

Приклад результату: `User #3: Maksym (maksym@itcollege.lviv.ua)`.

### 3. Методи класу та статичний метод

Статичний метод `say_hello(message="Hello to everyone!")` дозволяє змінити текст привітання аргументом:

```python
print(me.say_hello())
print(me.say_hello("Вітаю! Python і ООП"))
```

Метод класу `anonymous_user()` створює екземпляр із іменем `Anonymous`:

```python
@classmethod
def anonymous_user(cls):
    return cls("Anonymous")
```

### 4. Зміна домену, кількість букв та валідація

Метод `create_email(domain=None)` дозволяє передати нове значення після символу `@`:

```python
me.create_email("example.com")
```

Метод `name_length()` рахує кількість літер імені функцією `len()`.

Для контролю вхідних даних використано перевірку `name.isalpha()`:

```python
if name is not None and not name.isalpha():
    raise ValueError("Ім'я може містити лише літери!")
```

Тест із `MyName("Max123")` успішно вивів: `Ім'я може містити лише літери!`.

### 5. Запис даних у файл

Метод `save_to_file()` відкриває файл у режимі дописування (`"a"`) і додає рядок із повним описом користувача:

```python
def save_to_file(self, filename="users.txt") -> str:
    with open(filename, "a", encoding="utf-8") as file:
        file.write(self.full_name + "\n")
    return filename
```

Вміст [`users.txt`](users.txt) містить записи для всіх створених об'єктів.

### Результат виконання програми

Програма створила чотири об'єкти:

```text
Bohdan - User #1
Marta - User #2
Maksym - User #3
Anonymous - User #4
```

Підсумковий вивід показав:

```text
Elements in names tuple: 4
Objects in all_names: 4
Кількість об'єктів дорівнює кількості елементів, тому None не пропускається.
We are done. We created 4 names.
Validation test: Ім'я може містити лише літери!
```

## Відповіді на запитання

1. Коли передано `None`, конструктор підставляє ім'я `Anonymous`, тому створюється об'єкт із цим іменем. Це зроблено у виразі `name = "Anonymous" if name is None else name`.

2. Текст привітання змінюється передачею аргументу: `me.say_hello("Вітаю! Python і ООП")`. Без аргументу використовується стандартне значення `"Hello to everyone!"`.

3. Кількість літер повертає метод `name_length()`, який викликає вбудовану функцію `len()`.

4. У кортежі чотири елементи: `Bohdan`, `Marta`, `Maksym`, `None`. Створено чотири об'єкти, тому кількість однакова. Різниця у наведеному прикладі спостерігалась би лише тоді, коли два об'єкти створювалися з різними значеннями або елементи пропускались дублікатами ключів словника.

5. Метод `capitalize()` робить першу літеру імені великою, а решту малими.

6. Для змінного домену в `create_email(domain=None)` передається новий рядок, наприклад `"example.com"`.

7. Перевірка `name.isalpha()` не пропускає цифри та символи, а конструкція `raise ValueError(...)` піднімає відповідну помилку.

8. Властивість `full_name` формує рядок у форматі `User #<id>: <name> (<email>)`.

9. Метод `save_to_file()` дописує рядок у текстовий файл у кодуванні UTF-8.

## Скриншоти

### Запуск Python-файлу

![Запуск Python-файлу](pictures/python_run.png)

### Виконання Jupyter Notebook

![Виконання Jupyter Notebook](pictures/jupyter_run.png)

### Збереження даних у users.txt

![Файл users.txt](pictures/users_file.png)

## Висновок

- У роботі створено два файли з реалізацією ООП: `.py` і `.ipynb`.
- Мету роботи досягнуто: створено клас, його екземпляри та перевірено атрибути, властивості й методи різних видів.
- Отримано знання про змінні класу та екземпляра, конструктор, properties, classmethod, staticmethod, валідацію даних і збереження у файл.
- Всі завдання та індивідуальні модифікації виконано.
- Складностей виникло з формуванням контексту Jupyter і збереженням файлу, але код перевірено через ізольоване середовище `.venv`.
- Формат здачі з окремими програмними файлами та Markdown-звітом зручний для перевірки.
- Для покращення бажано використовувати автоматичний запуск Notebook і одразу прикріплювати скриншоти виконання до звіту.
