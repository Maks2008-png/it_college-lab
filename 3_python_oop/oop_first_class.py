class MyName:
    """Клас для представлення користувача та демонстрації основ ООП."""

    total_names = 0

    def __init__(self, name=None, domain="itcollege.lviv.ua") -> None:
        if name is not None and not name.isalpha():
            raise ValueError("Ім'я може містити лише літери!")

        if name is None:
            name = "Anonymous"

        self.name = name.capitalize()
        self.domain = domain
        MyName.total_names += 1
        self.my_id = MyName.total_names

    @property
    def whoami(self) -> str:
        return f"My name is {self.name}"

    @property
    def my_email(self) -> str:
        return self.create_email()

    def create_email(self, domain=None) -> str:
        email_domain = domain if domain is not None else self.domain
        return f"{self.name.lower()}@{email_domain}"

    @classmethod
    def anonymous_user(cls):
        return cls("Anonymous")

    @staticmethod
    def say_hello(message="Hello to everyone!") -> str:
        return f"You say: {message}"

    def name_length(self) -> int:
        return len(self.name)

    @property
    def full_name(self) -> str:
        return f"User #{self.my_id}: {self.name} ({self.my_email})"

    def save_to_file(self, filename="users.txt") -> str:
        with open(filename, "a", encoding="utf-8"):
            pass
        with open(filename, "a", encoding="utf-8") as file:
            file.write(self.full_name + "\n")
        return filename


print("Розпочинаємо створювати об'єкти!")

names = ("Bohdan", "Marta", "maksym", None)
all_names = {index: MyName(name) for index, name in enumerate(names, start=1)}

for index, me in all_names.items():
    print(
        f"{'>*<' * 20}\n"
        f"This is object: {me}\n"
        f"This is object attribute: {me.name} / {me.my_id}\n"
        f"This is {type(MyName.whoami)}: {me.whoami} / {me.my_email}\n"
        f"This is {type(me.create_email)} call: {me.create_email('example.com')}\n"
        f"This is static {type(MyName.say_hello)} with default: {me.say_hello()}\n"
        f"Custom greeting: {me.say_hello('Вітаю! Python і ООП') }\n"
        f"Name length: {me.name_length()}\n"
        f"Full name: {me.full_name}\n"
        f"This is class variable {type(MyName.total_names)}: "
        f"from class {MyName.total_names} / from object {me.total_names}\n"
        f"{'<*> ' * 20}"
    )

print(f"Elements in names tuple: {len(names)}")
print(f"Objects in all_names: {len(all_names)}")
print("Кількість об'єктів дорівнює кількості елементів, тому None не пропускається.")
print(f"We are done. We created {MyName.total_names} names.")

for me in all_names.values():
    me.save_to_file()

try:
    MyName("Max123")
except ValueError as error:
    print("Validation test:", error)
