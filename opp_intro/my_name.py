class MyName:
    """Розширений клас для зберігання імені користувача."""
    total_names = 0

    def __init__(self, name=None) -> None:
        # Зберігаємо поведінку прикладу викладача для None.
        name = name if name is not None else self.anonymous_user().name
        if not isinstance(name, str) or not name.isalpha():
            raise ValueError("Ім'я може містити лише літери!")
        self.name = name.capitalize()
        MyName.total_names += 1
        self.my_id = MyName.total_names

    @property
    def whoami(self) -> str:
        return f"My name is {self.name}"

    @property
    def my_email(self) -> str:
        return self.create_email()

    def create_email(self, domain="itcollege.lviv.ua") -> str:
        return f"{self.name}@{domain}"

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

    def save_to_file(self, filename="users.txt") -> None:
        with open(filename, "a", encoding="utf-8") as f:
            f.write(self.full_name + "\n")


class Student(MyName):
    """Студент — користувач із зазначеною групою."""

    def __init__(self, name=None, group="КН-31") -> None:
        super().__init__(name)
        self.group = group

    @property
    def full_name(self) -> str:
        return f"{super().full_name} — група {self.group}"


if __name__ == '__main__':
    print("Розпочинаємо створювати об'єкти!")
    names = ("Bohdan", "Marta", None, "Pavlo")
    all_names = {name: MyName(name) for name in names}

    for name, me in all_names.items():
        print(f"""
    {'>*<' * 20}
    This is object: {me}
    This is object attribute: {me.name} / {me.my_id}
    This is {type(MyName.whoami)}: {me.whoami} / {me.my_email}
    This is {type(me.create_email)} call: {me.create_email()}
    This is static {type(MyName.say_hello)} with defaults: {me.say_hello()}
    This is class variable {type(MyName.total_names)}: from class {MyName.total_names} / from object {me.total_names}
    {'<*>' * 20}""")

    print(f"We are done. We create {me.total_names} names! ??? Why {MyName.total_names}?")
