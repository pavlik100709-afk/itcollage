# Звіт до роботи

## Тема: Знайомство з ООП

### Мета роботи: Навчитись використовувати основні принципи ООП, розглянути атрибути, властивості, методи екземпляра, класу та статичні методи, створювати об'єкти та працювати з ними.

**Студент:** Волоско Павло Миколайович  
**Група:** КН-31  
**Дата:** 28.12.2026

---

### Виконання роботи

Створено [скрипт my_name.py](./my_name.py) та [ноутбук oop_intro.ipynb](./oop_intro.ipynb). Кожне індивідуальне завдання має окрему кодову комірку з коментарем, поясненням та результатом. Вивід нижче отримано під час перевірки коду у Python 3.12; завдання розраховано на Python 3.13+ і не використовує сторонніх бібліотек. При запуску в Jupyter стандартне представлення об'єктів може відрізнятися.

#### 1. Словниковий підхід

Словник дозволяє без перевірки записати недопустиму оцінку 550. Відповідальність за перевірку та обчислення лежить на кожному місці коду, яке працює з даними.

```python
students_marks = {
    "Любомир": {"ООП": 90, "Бази даних": 80},
    "Василь": {"ООП": 30, "Бази даних": 40},
}
print(students_marks["Любомир"]["ООП"])
students_marks["Василь"]["Математика"] = 550
print(students_marks["Василь"])
```

Результат:

```text
90
{'ООП': 30, 'Бази даних': 40, 'Математика': 550}
```

#### 2. Клас Student для зберігання оцінок

Клас об'єднує дані з методами їх обробки. set_mark перевіряє значення, average автоматично обчислює середнє, а best_subject повертає предмет з найбільшою оцінкою. Якщо оцінок немає, середнє дорівнює 0.0, а best_subject повертає None. _marks за домовленістю є внутрішнім атрибутом; це не абсолютна заборона доступу ззовні. Валідацію застосовано також до оцінок, отриманих через конструктор.

```python
class Student:
    def __init__(self, name: str, marks: dict[str, int]) -> None:
        self.name = name
        self._marks = {}
        for subject, mark in marks.items():
            self.set_mark(subject, mark)

    @property
    def average(self) -> float:
        if not self._marks:
            return 0.0
        return sum(self._marks.values()) / len(self._marks)

    def set_mark(self, subject: str, mark: int) -> None:
        if not isinstance(mark, int) or isinstance(mark, bool) or not 0 <= mark <= 100:
            raise ValueError("Оцінка має бути від 0 до 100")
        self._marks[subject] = mark

    def best_subject(self) -> str | None:
        return max(self._marks, key=self._marks.get) if self._marks else None

lubomyr = Student("Любомир", {"ООП": 90, "Бази даних": 80})
lubomyr.set_mark("Математика", 70)
print("Середня оцінка:", lubomyr.average)
print("Найкращий предмет:", lubomyr.best_subject())

try:
    lubomyr.set_mark("ООП", 150)
except ValueError as error:
    print("ValueError:", error)

print("Оцінка з ООП після перевірки:", lubomyr._marks["ООП"])
```

Результат:

```text
Середня оцінка: 80.0
Найкращий предмет: ООП
ValueError: Оцінка має бути від 0 до 100
Оцінка з ООП після перевірки: 90
```

#### 3. Динамічні атрибути

Атрибути в __init__ створюються під час ініціалізації кожного екземпляра. Динамічний атрибут group додано лише до об'єкта lubomyr, тому у vasyl він ще відсутній.

```python
# Додаємо атрибут лише до конкретного об'єкта після його створення.
lubomyr.group = "КН-31"
vasyl = Student("Василь", {"ООП": 30})
print("Група Любомира:", lubomyr.group)
print("Чи має Василь group:", hasattr(vasyl, "group"))
print("Чи має Василь name:", hasattr(vasyl, "name"))
```

Результат:

```text
Група Любомира: КН-31
Чи має Василь group: False
Чи має Василь name: True
```

#### 4. Перша програма на ООП

Початковий приклад із матеріалів завдання з доданим іменем Pavlo. total_names — спільний лічильник класу, name і my_id — атрибути екземпляра. Властивості whoami і my_email обчислюються при звертанні; create_email є методом екземпляра, anonymous_user — методом класу, say_hello — статичним методом. Адреси в стандартному текстовому представленні об'єктів змінюються між запусками.

```python
class MyName:
    """Клас для зберігання імені користувача."""
    total_names = 0

    def __init__(self, name=None) -> None:
        self.name = name if name is not None else self.anonymous_user().name
        MyName.total_names += 1
        self.my_id = self.total_names

    @property
    def whoami(self) -> str:
        return f"My name is {self.name}"

    @property
    def my_email(self) -> str:
        return self.create_email()

    def create_email(self) -> str:
        return f"{self.name}@itcollege.lviv.ua"

    @classmethod
    def anonymous_user(cls):
        return cls("Anonymous")

    @staticmethod
    def say_hello(message="Hello to everyone!") -> str:
        return f"You say: {message}"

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
```

Результат:

```text
Розпочинаємо створювати об'єкти!

>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
This is object: <__main__.MyName object at 0x7f8daa0385f0>
This is object attribute: Bohdan / 1
This is <class 'property'>: My name is Bohdan / Bohdan@itcollege.lviv.ua
This is <class 'method'> call: Bohdan@itcollege.lviv.ua
This is static <class 'function'> with defaults: You say: Hello to everyone!
This is class variable <class 'int'>: from class 5 / from object 5
<*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>

>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
This is object: <__main__.MyName object at 0x7f8daa038620>
This is object attribute: Marta / 2
This is <class 'property'>: My name is Marta / Marta@itcollege.lviv.ua
This is <class 'method'> call: Marta@itcollege.lviv.ua
This is static <class 'function'> with defaults: You say: Hello to everyone!
This is class variable <class 'int'>: from class 5 / from object 5
<*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>

>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
This is object: <__main__.MyName object at 0x7f8daa038650>
This is object attribute: Anonymous / 4
This is <class 'property'>: My name is Anonymous / Anonymous@itcollege.lviv.ua
This is <class 'method'> call: Anonymous@itcollege.lviv.ua
This is static <class 'function'> with defaults: You say: Hello to everyone!
This is class variable <class 'int'>: from class 5 / from object 5
<*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>

>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
This is object: <__main__.MyName object at 0x7f8daa038680>
This is object attribute: Pavlo / 5
This is <class 'property'>: My name is Pavlo / Pavlo@itcollege.lviv.ua
This is <class 'method'> call: Pavlo@itcollege.lviv.ua
This is static <class 'function'> with defaults: You say: Hello to everyone!
This is class variable <class 'int'>: from class 5 / from object 5
<*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>
We are done. We create 5 names! ??? Why 5?
```

**Вивід окремого скрипта my_name.py:**

```text
Розпочинаємо створювати об'єкти!

    >*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
    This is object: <__main__.MyName object at 0x7f1f5c663110>
    This is object attribute: Bohdan / 1
    This is <class 'property'>: My name is Bohdan / Bohdan@itcollege.lviv.ua
    This is <class 'method'> call: Bohdan@itcollege.lviv.ua
    This is static <class 'function'> with defaults: You say: Hello to everyone!
    This is class variable <class 'int'>: from class 5 / from object 5
    <*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>

    >*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
    This is object: <__main__.MyName object at 0x7f1f5c663170>
    This is object attribute: Marta / 2
    This is <class 'property'>: My name is Marta / Marta@itcollege.lviv.ua
    This is <class 'method'> call: Marta@itcollege.lviv.ua
    This is static <class 'function'> with defaults: You say: Hello to everyone!
    This is class variable <class 'int'>: from class 5 / from object 5
    <*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>

    >*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
    This is object: <__main__.MyName object at 0x7f1f5c6631d0>
    This is object attribute: Anonymous / 4
    This is <class 'property'>: My name is Anonymous / Anonymous@itcollege.lviv.ua
    This is <class 'method'> call: Anonymous@itcollege.lviv.ua
    This is static <class 'function'> with defaults: You say: Hello to everyone!
    This is class variable <class 'int'>: from class 5 / from object 5
    <*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>

    >*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<>*<
    This is object: <__main__.MyName object at 0x7f1f5c8238c0>
    This is object attribute: Pavlo / 5
    This is <class 'property'>: My name is Pavlo / Pavlo@itcollege.lviv.ua
    This is <class 'method'> call: Pavlo@itcollege.lviv.ua
    This is static <class 'function'> with defaults: You say: Hello to everyone!
    This is class variable <class 'int'>: from class 5 / from object 5
    <*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*><*>
We are done. We create 5 names! ??? Why 5?
```

#### 5.1. None та Anonymous

Коли name дорівнює None, __init__ викликає self.anonymous_user(). Метод класу створює cls('Anonymous') і повертає екземпляр; його name використовується зовнішнім конструктором.

```python
# У конструкторі при None викликається anonymous_user().
print("Передали:", None)
print("Отримане ім'я:", all_names[None].name)
print("ID анонімного об'єкта:", all_names[None].my_id)
```

Результат:

```text
Передали: None
Отримане ім'я: Anonymous
ID анонімного об'єкта: 4
```

#### 5.2. Власне привітання

Щоб змінити привітання, достатньо передати рядок параметром message. Метод працює без створення об'єкта, тому він статичний.

```python
# Метод say_hello приймає власний аргумент message.
print(MyName.say_hello())
print(MyName.say_hello("Привіт, групо КН-31!"))
```

Результат:

```text
You say: Hello to everyone!
You say: Привіт, групо КН-31!
```

#### 5.3. Порівняння кількості імен

Звичайно кожен елемент names призводить до створення одного екземпляра. Для None конструктор додатково створює тимчасовий MyName('Anonymous'), тож лічильник збільшується двічі. Маємо 4 елементи і 5 створених екземплярів. Додатковий об'єкт не зберігається в all_names.

```python
# У names чотири елементи, але None створює додатковий екземпляр.
print("Кількість елементів names:", len(names))
print("Кількість створених об'єктів:", MyName.total_names)
print("Різниця:", MyName.total_names - len(names))
assert len(names) == 4 and MyName.total_names == 5
```

Результат:

```text
Кількість елементів names: 4
Кількість створених об'єктів: 5
Різниця: 1
```

#### 6. Розширений клас MyName

Ця комірка містить повну вдосконалену версію класу: метод довжини імені, нормалізацію, перевірку, налаштування домену, властивість full_name та запис у файл. Поведінка з None збережена, щоб пояснити різницю лічильника. Це нове визначення класу, тому його лічильник починається з нуля. Та сама реалізація використана в my_name.py.

```python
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
```

Клас визначено без помилок; його методи перевірено у наступних завданнях.

#### 6.1. Кількість букв в імені

Функція len повертає кількість символів рядка. Для імені Pavlo це 5.

```python
# Метод name_length повертає len(self.name).
pavlo = MyName("Pavlo")
print("Ім'я:", pavlo.name)
print("Кількість букв:", pavlo.name_length())
assert pavlo.name_length() == 5
```

Результат:

```text
Ім'я: Pavlo
Кількість букв: 5
```

#### 6.2. Велика перша літера

capitalize() робить перший символ великим, а решту — малими.

```python
# У __init__ викликається name.capitalize().
user = MyName("pAVlo")
print("Початкове ім'я: pAVlo")
print("Після capitalize:", user.name)
assert user.name == "Pavlo"
```

Результат:

```text
Початкове ім'я: pAVlo
Після capitalize: Pavlo
```

#### 6.3. Змінюваний домен електронної пошти

За замовчуванням використовується домен itcollege.lviv.ua, але метод приймає інший рядок. Властивість my_email використовує стандартний домен.

```python
# create_email(domain="itcollege.lviv.ua")
print("Стандартний домен:", pavlo.create_email())
print("Власний домен:", pavlo.create_email("example.com"))
assert pavlo.create_email("example.com") == "Pavlo@example.com"
```

Результат:

```text
Стандартний домен: Pavlo@itcollege.lviv.ua
Власний домен: Pavlo@example.com
```

#### 6.4. Перевірка імені

isalpha() повертає True для непорожнього рядка, що містить лише літери (також українські). Цифри, знаки пунктуації та порожній рядок спричиняють ValueError. Перехоплення винятку дозволяє виконати всі комірки без зупинки.

```python
# Перевіряємо, що isalpha() не пропускає цифри та символи.
for invalid_name in ("Pavlo123", "Pavlo!", ""):
    try:
        MyName(invalid_name)
    except ValueError as error:
        print(f"{invalid_name!r}: {error}")

ukrainian = MyName("павло")
print("Правильне ім'я:", ukrainian.name)
assert ukrainian.name == "Павло"
```

Результат:

```text
'Pavlo123': Ім'я може містити лише літери!
'Pavlo!': Ім'я може містити лише літери!
'': Ім'я може містити лише літери!
Правильне ім'я: Павло
```

#### 6.5. Властивість full_name

full_name використовує @property, збираючи ID, ім'я та електронну адресу в один рядок.

```python
# До властивості звертаємося без круглих дужок.
print(pavlo.full_name)
assert pavlo.full_name == f"User #{pavlo.my_id}: Pavlo (Pavlo@itcollege.lviv.ua)"
```

Результат:

```text
User #1: Pavlo (Pavlo@itcollege.lviv.ua)
```

#### 6.6. Збереження у файл

Режим a додає записи, не видаляючи попередні. Кодування UTF-8 зберігає український текст. При повторному запуску записи дописуються в кінець, тому показано останні два рядки. users.txt є згенерованим файлом; у .gitignore додано правило, яке виключає його з Git.

```python
# Якщо ноутбук стартував з кореня репозиторію, обираємо папку роботи.
from pathlib import Path
import os

if Path("oop_intro/oop_intro.ipynb").is_file():
    os.chdir("oop_intro")
pavlo.save_to_file()
ukrainian.save_to_file()
with open("users.txt", "r", encoding="utf-8") as f:
    lines = f.read().splitlines()
print("Два останні записи:")
for line in lines[-2:]:
    print(line)
assert lines[-2:] == [pavlo.full_name, ukrainian.full_name]
```

Результат:

```text
Два останні записи:
User #1: Pavlo (Pavlo@itcollege.lviv.ua)
User #3: Павло (Павло@itcollege.lviv.ua)
```

#### 7. Додаткове завдання — успадкування

Student(MyName) успадковує методи та властивості MyName, додає group і перевизначає full_name через super(). Тут Student — новий приклад класу, відмінний від класу для оцінок на початку ноутбука.

```python
class Student(MyName):
    """Студент — користувач із зазначеною групою."""

    def __init__(self, name=None, group="КН-31") -> None:
        super().__init__(name)
        self.group = group

    @property
    def full_name(self) -> str:
        return f"{super().full_name} — група {self.group}"

student = Student("pavlo", "КН-31")
print(student.full_name)
print("Чи є Student екземпляром MyName:", isinstance(student, MyName))
print("Кількість букв:", student.name_length())
assert student.group == "КН-31"
assert student.full_name.endswith("— група КН-31")
```

Результат:

```text
User #4: Pavlo (Pavlo@itcollege.lviv.ua) — група КН-31
Чи є Student екземпляром MyName: True
Кількість букв: 5
```

---

### Відповіді на контрольні питання

1. **Чим відрізняються змінна класу та атрибут екземпляра?**  
   Змінна класу створюється в тілі класу та є спільною для його екземплярів. Атрибут екземпляра належить конкретному об'єкту, зазвичай створюється через self у __init__ і може мати різне значення у кожного об'єкта.

2. **Коли використовують @classmethod, а коли @staticmethod?**  
   @classmethod передає клас першим параметром cls і використовується, наприклад, для альтернативних способів створення об'єктів. @staticmethod не отримує ні self, ні cls і підходить для допоміжної функції, пов'язаної з класом, але незалежної від стану об'єкта або класу.

3. **Для чого потрібен декоратор @property?**  
   Він дозволяє звертатися до методу як до звичайного атрибута без круглих дужок. Властивість дає змогу обчислювати значення динамічно, наприклад середню оцінку або повний запис користувача.

4. **Що таке self та коли викликається __init__?**  
   self — посилання на поточний екземпляр, через яке методи можуть звертатися до його атрибутів. Метод __init__ автоматично викликається після створення нового екземпляра класу та ініціалізує його стан.

---

### Список використаних джерел / використання AI

- [Матеріали курсу на GitHub](https://github.com/BobasB/it_college).
- [Шаблон звіту викладача](https://github.com/BobasB/it_college/blob/main/reports/README.md).
- [Документація Python](https://docs.python.org/3/).
- AI: ChatGPT допоміг підготувати приклади, пояснення та перевірити їх виконання. Запит: «Знайомство з ООП» з повним переліком вимог викладача. Додано ім'я Pavlo, перевірку оцінок, обробку винятків, нові методи, успадкування та правило ігнорування users.txt. Перед здачею слід самостійно запустити код і перевірити результати.

---

### Висновок:

Під час роботи було створено класи для зберігання оцінок та імен користувачів, розглянуто атрибути екземпляра, змінні класу, властивості, методи екземпляра, класу і статичні методи. Реалізовано перевірку імені, створення електронної адреси, підрахунок літер, запис у файл та успадкування. Мету виконано на рівні підготовлених і перевірених прикладів, відповіді на всі контрольні питання наведено. Особливість роботи полягає у тому, що створення анонімного користувача збільшує лічильник двічі; це пояснено та перевірено. Формат Jupyter Notebook зручний, бо дозволяє виконувати кожне завдання окремо й бачити його результат. Для покращення можна додавати більше прикладів із реальними задачами та тестувати граничні значення. Окремі матеріали лекції не були надані, тому використано приклади з інструкції та власні демонстрації.
