# Звіт до роботи

**Виконав:** Волоско Павло Миколайович  
**Група:** КН-31  
**Дата:** 28.12.2026

## Тема роботи
Основи програмування на Python.

## Мета роботи
Навчитись застосовувати основні конструкції мови Python, виконати приклади та за допомогою AI створити власні приклади, які демонструють особливості конструкцій мови.

## Виконання роботи

Роботу оформлено як [Jupyter Notebook](./python_basics.ipynb). Нижче наведено код та фактичний текстовий вивід під час перевірки комірок у Python. Для випадкових прикладів і вимірювання часу результат може відрізнятися при повторному запуску. Умовні дані студентів у прикладах вигадані.

### 1.1. Типи даних

str — рядок; int — ціле число; float — дійсне число. list — змінювана впорядкована послідовність; tuple — незмінна впорядкована послідовність; set — змінювана невпорядкована множина унікальних хешованих елементів; dict — змінюване відображення «ключ → значення». Ключі словника мають бути хешованими. Порядок виводу set може змінюватися.

**Код:**

```python
# Якщо ноутбук запущено з кореня репозиторію, перейти до папки роботи.
from pathlib import Path
import os
import sys

if Path("python_basics/python_basics.ipynb").is_file():
    os.chdir("python_basics")
if str(Path.cwd()) not in sys.path:
    sys.path.insert(0, str(Path.cwd()))

a = "змінна з текстом"
a1 = 'a'
b = 1
b1 = 1.1
c = ["a", 1, 1.25, "Слово", a]
d = {"a": "Слово", "b": 1, a: b}
e = ("a", a)
f = {"ss", a, b}

variables = {"a": a, "a1": a1, "b": b, "b1": b1,
             "c": c, "d": d, "e": e, "f": f}
for name, value in variables.items():
    print(f"{name} = {value!r}; тип: {type(value).__name__}")
print("Унікальні числа:", {1, 2, 2, 3})
```

**Результат виконання:**

```text
a = 'змінна з текстом'; тип: str
a1 = 'a'; тип: str
b = 1; тип: int
b1 = 1.1; тип: float
c = ['a', 1, 1.25, 'Слово', 'змінна з текстом']; тип: list
d = {'a': 'Слово', 'b': 1, 'змінна з текстом': 1}; тип: dict
e = ('a', 'змінна з текстом'); тип: tuple
f = {'змінна з текстом', 'ss', 1}; тип: set
Унікальні числа: {1, 2, 3}
```

### 1.2. Константи та ключові слова

True та False — логічні значення, None означає відсутність значення. Ключові слова не можна використовувати як звичайні імена змінних.

**Код:**

```python
import keyword

print("Перша константа:", True)
print(f"Як можна так робити вивід? {True}")
print("Інші константи:", False, None)
help("keywords")
print("Ключові слова:", keyword.kwlist)
```

**Результат виконання:**

```text
Перша константа: True
Як можна так робити вивід? True
Інші константи: False None

Here is a list of the Python keywords.  Enter any keyword to get more help.

False               class               from                or
None                continue            global              pass
True                def                 if                  raise
and                 del                 import              return
as                  elif                in                  try
assert              else                is                  while
async               except              lambda              with
await               finally             nonlocal            yield
break               for                 not                 

Ключові слова: ['False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await', 'break', 'class', 'continue', 'def', 'del', 'elif', 'else', 'except', 'finally', 'for', 'from', 'global', 'if', 'import', 'in', 'is', 'lambda', 'nonlocal', 'not', 'or', 'pass', 'raise', 'return', 'try', 'while', 'with', 'yield']
```

### 1.3. Вбудовані функції

abs повертає модуль числа, len — кількість елементів, sum — суму.

**Код:**

```python
print(abs(-12.5), f"є рівним {abs(12.5)}",
      "і якщо порівняти то:", abs(-12.5) == abs(12.5))
numbers = [3, 7, 2, 9]
print("len:", len(numbers))
print("sum:", sum(numbers))
```

**Результат виконання:**

```text
12.5 є рівним 12.5 і якщо порівняти то: True
len: 4
sum: 21
```

### 1.4. Цикли for, break та while

else у for виконується після нормального завершення циклу, а break перериває цикл і пропускає else. while виконується, доки умова істинна.

**Код:**

```python
letters = ["a", "b", "c"]
for i in range(len(letters)):
    print(f"На позиції {i} знаходиться буква {letters[i]}")
else:
    print("Блок else виконується, якщо цикл завершився без break")

print("Цикл з break:")
for letter in letters:
    print(letter)
    if letter == "b":
        break
else:
    print("Цей рядок не буде виведений")

print("Цикл while:")
count = 1
while count <= 3:
    print(count)
    count += 1
```

**Результат виконання:**

```text
На позиції 0 знаходиться буква a
На позиції 1 знаходиться буква b
На позиції 2 знаходиться буква c
Блок else виконується, якщо цикл завершився без break
Цикл з break:
a
b
Цикл while:
1
2
3
```

### 1.5. Розгалуження

if перевіряє умову, elif — наступну умову, else — альтернативу. Тернарний вираз дозволяє коротко вибрати одне з двох значень.

**Код:**

```python
from random import randint

A = randint(0, 1)
print(f"Значить A={A}" if A else "Але може бути що A={}".format(A))

mark = 85
if mark >= 90:
    print("Відмінно")
elif mark >= 60:
    print("Зараховано")
else:
    print("Не зараховано")

number = 12
print("Парне" if number % 2 == 0 else "Непарне")
```

**Результат виконання:**

```text
Значить A=1
Зараховано
Парне
```

### 1.6. try, except, finally

try містить код, у якому можливий виняток; except обробляє конкретну помилку; finally виконується після try/except незалежно від того, чи виник виняток.

**Код:**

```python
A = 0
try:
    print("Що буде якщо", 10 / A, "?")
except ZeroDivisionError as error:
    print("Помилка:", error)
finally:
    print("Перевірка завершена")

# Власний приклад
try:
    number = int("Python")
except ValueError:
    print("Неможливо перетворити текст на число")
finally:
    print("Обробку введення завершено")
```

**Результат виконання:**

```text
Помилка: division by zero
Перевірка завершена
Неможливо перетворити текст на число
Обробку введення завершено
```

### 1.7. Контекстний менеджер with

Контекстний менеджер with автоматично закриває файл, навіть якщо під час роботи виникне помилка. Перші три рядки звіту виводяться для стислості.

**Код:**

```python
try:
    with open("README.md", "r", encoding="utf-8") as f:
        for number, line in enumerate(f, start=1):
            if number > 3:
                break
            print(f"{number}) {line.rstrip()}")
    print("Файл закрито:", f.closed)
except FileNotFoundError:
    print("README.md не знайдено")

# Власний приклад створення й читання файлу
with open("note.txt", "w", encoding="utf-8") as f:
    f.write("Вивчаю Python")
with open("note.txt", "r", encoding="utf-8") as f:
    print(f.read())
```

**Результат виконання:**

```text
1) # Звіт до роботи
2) 
3) **Виконав:** Волоско Павло Миколайович
Файл закрито: True
Вивчаю Python
```

### 1.8. Lambda-функції

Lambda — коротка функція з одним виразом, результат якого повертається автоматично. Її зручно передавати як аргумент, наприклад key у sorted.

**Код:**

```python
def a_b_func(a, b):
    return a, b

this_is_lambda = lambda first, age: f"Автор: {first}, число: {age}"
print(this_is_lambda("Богдан", 100_000))
print(this_is_lambda(*a_b_func("a", 1)))

# Власний приклад
square = lambda x: x ** 2
print("Квадрат числа 5:", square(5))
students = [("Іван", 74), ("Марія", 95), ("Олег", 83)]
print(sorted(students, key=lambda item: item[1], reverse=True))
```

**Результат виконання:**

```text
Автор: Богдан, число: 100000
Автор: a, число: 1
Квадрат числа 5: 25
[('Марія', 95), ('Олег', 83), ('Іван', 74)]
```

### 1.9. Приклади від AI

**Запит до AI:** «Я вивчаю основи Python із використанням Jupyter Notebook. Поясни основні конструкції Python та наведи прості приклади коду для початківця».

**Відповідь AI:** Python має змінні, типи даних, умовні оператори, цикли, функції та колекції. У Jupyter Notebook можна перевіряти код частинами, а Markdown-комірки використовувати для пояснень. Список балів дозволяє продемонструвати змінні, sum, len і генератор списку, а словник — зберігання пар «предмет → оцінка» та перебір циклом. Код нижче перевірено виконанням.

**Код:**

```python
# Приклад від ChatGPT: обчислення середнього бала
grades = [85, 90, 75, 100]
average = sum(grades) / len(grades)
above_average = [grade for grade in grades if grade > average]
print("Середній бал:", average)
print("Вище середнього:", above_average)

# Приклад від ChatGPT: словник і цикл
subjects = {"Python": 95, "Математика": 85}
for subject, grade in subjects.items():
    print(f"{subject}: {grade}")
```

**Результат виконання:**

```text
Середній бал: 87.5
Вище середнього: [90, 100]
Python: 95
Математика: 85
```

### 2.1. Типи помилок

ZeroDivisionError — ділення на нуль; IndexError — індекс за межами списку; ValueError — значення не відповідає очікуваному формату; KeyError — відсутній ключ; TypeError — операція з несумісними типами; FileNotFoundError — відсутній файл. Використано фіксований seed для відтворення випадкових чисел.

**Код:**

```python
import random
rng = random.Random(31)
for i in range(5):
    n = rng.randint(0, 2)
    try:
        print(f"{i} / {n} = {i / n}")
    except ZeroDivisionError:
        print(f"Ділити {i} на {n} неможливо")

numbers = [1, 2]
for i in range(4):
    try:
        print(numbers[i])
    except IndexError:
        print(f"У списку лише {len(numbers)} елементи")

def read_int(text: str) -> int:
    try:
        return int(text)
    except ValueError:
        print(f"'{text}' - це не ціле число")
        return 0

print(read_int("12"), read_int("abc"))

try:
    print({"name": "Павло"}["age"])
except KeyError:
    print("KeyError: ключ відсутній у словнику")

try:
    print("1" + 1)
except TypeError:
    print("TypeError: несумісні типи")

from tempfile import TemporaryDirectory
from pathlib import Path
with TemporaryDirectory() as directory:
    try:
        with open(Path(directory) / "missing.txt", encoding="utf-8") as f:
            print(f.read())
    except FileNotFoundError:
        print("FileNotFoundError: файл не знайдено")
```

**Результат виконання:**

```text
Ділити 0 на 0 неможливо
1 / 1 = 1.0
Ділити 2 на 0 неможливо
3 / 1 = 3.0
Ділити 4 на 0 неможливо
1
2
У списку лише 2 елементи
У списку лише 2 елементи
'abc' - це не ціле число
12 0
KeyError: ключ відсутній у словнику
TypeError: несумісні типи
FileNotFoundError: файл не знайдено
```

### 2.2. Робота з файлами та Markdown-таблиця

Режим r читає файл, w створює або перезаписує файл, a дописує в кінець. Для кирилиці вказано UTF-8. Для умовних балів обрано шкалу A: 90–100, B: 80–89, C: 70–79, D: 60–69, E: 50–59, F: 0–49. Таблицю можна відкрити у [table.md](./table.md) та переглянути в VS Code клавішами Ctrl+Shift+V.

**Код:**

```python
with open("table_example.md", "w", encoding="utf-8") as f:
    f.write("| Ім'я | Бал |\n")
    f.write("|------|-----|\n")
for name, mark in [("Іван", 5), ("Марія", 4)]:
    with open("table_example.md", "a", encoding="utf-8") as f:
        f.write(f"| {name} | {mark} |\n")
with open("table_example.md", "r", encoding="utf-8") as f:
    print(f.read())
print("Файл закрито:", f.closed)

def letter_grade(score):
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    if score >= 50:
        return "E"
    return "F"

students = [("Павло", 95), ("Іван", 83), ("Марія", 76),
            ("Олег", 65), ("Анна", 45)]
with open("table.md", "w", encoding="utf-8") as f:
    f.write("| № | Ім'я | Бал (0–100) | Оцінка |\n")
    f.write("|---|------|-----------:|:------:|\n")
for i, (name, score) in enumerate(students, start=1):
    with open("table.md", "a", encoding="utf-8") as f:
        f.write(f"| {i} | {name} | {score} | {letter_grade(score)} |\n")
with open("table.md", "r", encoding="utf-8") as f:
    print(f.read())
```

**Результат виконання:**

```text
| Ім'я | Бал |
|------|-----|
| Іван | 5 |
| Марія | 4 |

Файл закрито: True
| № | Ім'я | Бал (0–100) | Оцінка |
|---|------|-----------:|:------:|
| 1 | Павло | 95 | A |
| 2 | Іван | 83 | B |
| 3 | Марія | 76 | C |
| 4 | Олег | 65 | D |
| 5 | Анна | 45 | F |

```

**Готова таблиця:**

| № | Ім'я | Бал (0–100) | Оцінка |
|---|------|-----------:|:------:|
| 1 | Павло | 95 | A |
| 2 | Іван | 83 | B |
| 3 | Марія | 76 | C |
| 4 | Олег | 65 | D |
| 5 | Анна | 45 | F |

### 2.3. Формат JSON

JSON — текстовий формат збереження та передачі структурованих даних. ensure_ascii=False залишає українські символи читабельними, не замінюючи їх послідовностями Unicode-escape. indent=4 форматує файл з відступами.

**Код:**

```python
import json

data = {"група": "КН-31", "студенти": [{"ім'я": "Іван", "бал": 5}]}
with open("data_example.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=4)
with open("data_example.json", encoding="utf-8") as f:
    loaded = json.load(f)
print(loaded["студенти"][0]["ім'я"], loaded == data)

# Три власні об'єкти
books = [
    {"назва": "Основи Python", "сторінок": 120},
    {"назва": "Алгоритми", "сторінок": 200},
    {"назва": "Бази даних", "сторінок": 150},
]
with open("data.json", "w", encoding="utf-8") as f:
    json.dump(books, f, ensure_ascii=False, indent=4)
with open("data.json", "r", encoding="utf-8") as f:
    loaded_books = json.load(f)
print("Назва другої книги:", loaded_books[1]["назва"])
print("Дані збігаються:", loaded_books == books)
```

**Результат виконання:**

```text
Іван True
Назва другої книги: Алгоритми
Дані збігаються: True
```

### 2.4. Функції, типи та функції як аргументи

Функція дозволяє повторно використовувати код (DRY). Функції можна передавати як аргументи. Анотації типів допомагають читати код, але Python не забезпечує їх автоматичну перевірку під час виконання.

**Код:**

```python
def square_if_positive(x: int) -> int:
    """Повертає квадрат подвоєного додатного числа, інакше 0."""
    return (x * 2) ** 2 if x > 0 else 0

as_lambda = lambda x: (x * 2) ** 2 if x > 0 else 0
print([square_if_positive(x) for x in range(-2, 3)])
print([square_if_positive(x) for x in range(-2, 3)] ==
      [as_lambda(x) for x in range(-2, 3)])

def apply(func, value):
    return func(value)

print(apply(square_if_positive, 3), apply(lambda v: v + 1, 3))
```

**Результат виконання:**

```text
[0, 0, 0, 4, 16]
True
36 4
```

### 2.5. Декоратори timer, log_call та retry

Декоратор доповнює поведінку функції без зміни її тіла. wraps зберігає метадані вихідної функції (ім’я, docstring). log_call виводить ім’я й аргументи, retry повторює виклик не більше заданої кількості спроб і повторно піднімає останню помилку, якщо всі спроби невдалі. Тут широкий Exception використано навмисно для універсального декоратора.

**Код:**

```python
import time
from functools import wraps

def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"{func.__name__} виконалась за {time.perf_counter() - start:.6f} с")
        return result
    return wrapper

@timer
def slow_sum(n: int) -> int:
    return sum(range(n))

print(slow_sum(100_000))

def log_call(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Виклик {func.__name__}: args={args}, kwargs={kwargs}")
        return func(*args, **kwargs)
    return wrapper

@log_call
def add(a, b):
    return a + b

@log_call
def greet(name):
    return f"Привіт, {name}!"

print(add(3, 5))
print(greet(name="Павло"))

def retry(times):
    if times < 1:
        raise ValueError("Кількість спроб має бути додатною")
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as error:
                    print(f"Спроба {attempt}: {error}")
                    if attempt == times:
                        raise
        return wrapper
    return decorator

attempts = 0
@retry(3)
def unstable():
    global attempts
    attempts += 1
    if attempts < 3:
        raise RuntimeError("Тимчасова помилка")
    return "Успішно з третьої спроби"

print(unstable())
```

**Результат виконання:**

```text
slow_sum виконалась за 0.001725 с
4999950000
Виклик add: args=(3, 5), kwargs={}
8
Виклик greet: args=(), kwargs={'name': 'Павло'}
Привіт, Павло!
Спроба 1: Тимчасова помилка
Спроба 2: Тимчасова помилка
Успішно з третьої спроби
```

### 2.6. Міні-проєкт «Вгадай число» — функції

Гра починається з 50, випадкове число обирається з 10, 20, …, 100. Команди w та s змінюють поточне число на 10 у відповідному напрямі. Кроком вважається успішне переміщення, а статистика враховує всі введені команди, зокрема невідомі. Підсумок кожної гри додається до results.json. Можна грати вручну через файл guess_number.py; для перевірки нижче використано демонстраційні команди.

**Код:**

```python
import json
import random
from pathlib import Path

ACTIONS = {"w": "Збільшити", "s": "Зменшити", "0": "Вийти"}

def choose_target():
    return random.choice(range(10, 101, 10))

def move(current, command):
    if command == "w":
        return min(100, current + 10)
    if command == "s":
        return max(10, current - 10)
    return current

def save_result(result, path="results.json"):
    path = Path(path)
    if path.exists():
        with path.open("r", encoding="utf-8") as f:
            history = json.load(f)
    else:
        history = []
    history.append(result)
    with path.open("w", encoding="utf-8") as f:
        json.dump(history, f, ensure_ascii=False, indent=4)

def play_game(name, target=None, input_func=input, output_func=print,
              path="results.json"):
    if target is None:
        target = choose_target()
    if target not in range(10, 101, 10):
        raise ValueError("Неправильне загадане число")
    current = 50
    steps = 0
    stats = {}
    output_func("Гра «Вгадай число»")
    output_func("Команди: w (+10), s (-10), 0 (вихід)")
    while current != target:
        output_func(f"Поточне число: {current}. " +
                    ("Збільшуй!" if current < target else "Зменшуй!"))
        command = input_func("Команда: ").strip().lower()
        stats[command] = stats.get(command, 0) + 1
        if command not in ACTIONS:
            output_func("Невідома команда. Введіть w, s або 0.")
            continue
        if command == "0":
            break
        next_value = move(current, command)
        if next_value != current:
            steps += 1
        current = next_value

    won = current == target
    output_func("Вітаю, ти вгадав число!" if won else "Гру завершено.")
    output_func(f"Загадане число: {target}; кроків: {steps}")
    output_func(f"Статистика: {stats}")
    result = {"ім'я": name, "кількість_кроків": steps,
              "перемога": won, "статистика": stats}
    save_result(result, path)
    return result

print("Доступні дії:", ACTIONS)
```

**Результат виконання:**

```text
Доступні дії: {'w': 'Збільшити', 's': 'Зменшити', '0': 'Вийти'}
```

### 2.6.1. Демонстрація гри

У демонстрації перевірено помилкову команду x, два кроки до числа 70 та запис результату в JSON. Щоб зіграти самостійно, у терміналі з кореня репозиторію виконайте python python_basics/guess_number.py або скористайтеся кнопкою Run Python File для цього файлу.

**Код:**

```python
# Фіксоване число і сценарій дозволяють виконати ноутбук без очікування input.
commands = iter(["x", "w", "w"])
def demo_input(prompt):
    command = next(commands)
    print(prompt + command)
    return command

result = play_game("Павло", target=70, input_func=demo_input)
with open("results.json", encoding="utf-8") as f:
    history = json.load(f)
print("Останній запис:", history[-1])
```

**Результат виконання:**

```text
Гра «Вгадай число»
Команди: w (+10), s (-10), 0 (вихід)
Поточне число: 50. Збільшуй!
Команда: x
Невідома команда. Введіть w, s або 0.
Поточне число: 50. Збільшуй!
Команда: w
Поточне число: 60. Збільшуй!
Команда: w
Вітаю, ти вгадав число!
Загадане число: 70; кроків: 2
Статистика: {'x': 1, 'w': 2}
Останній запис: {"ім'я": 'Павло', 'кількість_кроків': 2, 'перемога': True, 'статистика': {'x': 1, 'w': 2}}
```

### 2.6.2. Unit-тести гри

Чотири детерміновані тести перевіряють переміщення та межі, допустимість випадкової цілі, перемогу, невідому команду, вихід і збереження історії. У тестах ціль задано параметром, а файли створюються в тимчасових папках.

**Код:**

```python
import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
import json
from guess_number import move, play_game, choose_target

class GameTests(unittest.TestCase):
    def test_move(self):
        self.assertEqual(move(50, "w"), 60)
        self.assertEqual(move(50, "s"), 40)
        self.assertEqual(move(100, "w"), 100)
        self.assertEqual(move(10, "s"), 10)

    def test_target(self):
        self.assertIn(choose_target(), range(10, 101, 10))

    def test_win_and_invalid_command(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "results.json"
            commands = iter(["x", "w", "w"])
            messages = []
            result = play_game("Тест", 70, lambda _: next(commands),
                               messages.append, path)
            self.assertTrue(result["перемога"])
            self.assertEqual(result["кількість_кроків"], 2)
            self.assertEqual(result["статистика"], {"x": 1, "w": 2})
            self.assertTrue(any("Невідома" in text for text in messages))
            self.assertEqual(json.loads(path.read_text(encoding="utf-8")), [result])

    def test_exit_and_history(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "results.json"
            quiet = lambda _: None
            result = play_game("Тест", 80, lambda _: "0", quiet, path)
            self.assertFalse(result["перемога"])
            self.assertEqual(result["кількість_кроків"], 0)
            second = play_game("Тест", 50, lambda _: "0", quiet, path)
            self.assertTrue(second["перемога"])
            self.assertEqual(json.loads(path.read_text(encoding="utf-8")),
                             [result, second])

import sys
suite = unittest.defaultTestLoader.loadTestsFromTestCase(GameTests)
test_result = unittest.TextTestRunner(stream=sys.stdout, verbosity=2).run(suite)
assert test_result.wasSuccessful()
```

**Результат виконання:**

```text
test_exit_and_history (__notebook__.GameTests.test_exit_and_history) ... ok
test_move (__notebook__.GameTests.test_move) ... ok
test_target (__notebook__.GameTests.test_target) ... ok
test_win_and_invalid_command (__notebook__.GameTests.test_win_and_invalid_command) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.001s

OK
```

### 3.1. Додаткове завдання — парність числа

Програма використовує input, if/else і перехоплює ValueError. Демонстраційні значення подаються автоматично, щоб Run All не зупинявся для введення.

**Код:**

```python
from unittest.mock import patch

def check_even():
    try:
        number = int(input("Введіть ціле число: "))
        if number % 2 == 0:
            print("Число парне")
        else:
            print("Число непарне")
    except ValueError:
        print("Помилка: потрібно ввести ціле число")

# Демонстраційний запуск із трьома варіантами вводу.
for example in ["12", "7", "abc"]:
    print("Введено:", example)
    with patch("builtins.input", return_value=example):
        check_even()
# Для ручного введення можна окремо викликати check_even().
```

**Результат виконання:**

```text
Введено: 12
Число парне
Введено: 7
Число непарне
Введено: abc
Помилка: потрібно ввести ціле число
```

### 3.2. Додаткове завдання — числа вище середнього

Створено 10 випадкових цілих чисел і відібрано значення, більші за середнє, за допомогою list comprehension. Seed забезпечує однаковий приклад при повторній перевірці.

**Код:**

```python
import random

rng = random.Random(42)
numbers = [rng.randint(1, 100) for _ in range(10)]
average = sum(numbers) / len(numbers)
greater = [number for number in numbers if number > average]
print("Числа:", numbers)
print("Середнє:", average)
print("Більші за середнє:", greater)
```

**Результат виконання:**

```text
Числа: [82, 15, 4, 95, 36, 32, 29, 18, 95, 14]
Середнє: 42.0
Більші за середнє: [82, 95, 95]
```

### 3.3. Додаткове завдання — count_words

Функція переводить текст у нижній регістр, розділяє його на слова, прибирає прості розділові знаки по краях і підраховує кількість входжень через dict.get.

**Код:**

```python
def count_words(text):
    counts = {}
    for word in text.lower().split():
        word = word.strip(".,!?;:")
        if word:
            counts[word] = counts.get(word, 0) + 1
    return counts

print(count_words("Python Python код"))
print(count_words("Привіт, світ! Привіт"))
assert count_words("Python Python код") == {"python": 2, "код": 1}
assert count_words("Привіт, світ! Привіт") == {"привіт": 2, "світ": 1}
print("Обидва тести пройдено")
```

**Результат виконання:**

```text
{'python': 2, 'код': 1}
{'привіт': 2, 'світ': 1}
Обидва тести пройдено
```

## Контрольні питання

1. **Чим відрізняються list, tuple, set, dict? Які з них змінювані?**  
   list — впорядкований змінюваний список; tuple — впорядкований незмінний кортеж; set — змінювана множина унікальних елементів без гарантованого порядку; dict — змінюваний словник пар «ключ — значення».

2. **Коли виконується блок else у циклі for?**  
   Якщо цикл завершився нормально, тобто без break (навіть якщо ітерацій не було).

3. **Для чого потрібен finally у try?**  
   Для дій, які необхідно виконати після try незалежно від виникнення винятку, наприклад для звільнення ресурсів.

4. **Чому краще використовувати with open(...)?**  
   Файл автоматично закривається після виходу з блоку, у тому числі при винятку.

5. **Чим режими відкриття файлу "w" та "a" відрізняються?**  
   w перезаписує наявний файл або створює новий, a додає дані у кінець, не стираючи старий вміст.

6. **Що таке lambda-функція і чим вона відрізняється від звичайної?**  
   Lambda створює функцію з одного виразу та не потребує return. Звичайна def-функція може містити кілька інструкцій.

7. **Що таке декоратор і для чого потрібен functools.wraps?**  
   Декоратор обгортає функцію, щоб додати можливості без зміни її коду. wraps зберігає ім'я, документацію та інші метадані оригінальної функції.

8. **Коли краще ловити конкретний виняток, а коли Exception?**  
   Конкретний виняток слід ловити, коли відома очікувана помилка. Exception доречний у загальному обробнику, наприклад у retry, якщо помилку потрібно повторити або передати далі, але не приховувати.

## Використані джерела / використання AI

- [Завдання викладача та матеріали курсу](https://github.com/BobasB/it_college).
- [Шаблон звіту](https://github.com/BobasB/it_college/blob/main/reports/README.md).
- [Документація Python](https://docs.python.org/3/).
- ChatGPT — пояснення конструкцій, підготовка прикладів та допомога з тестуванням. Запит і відповідь наведено у пункті 1.9.

## Висновок

Під час роботи було розглянуто типи даних, цикли, розгалуження, обробку винятків, роботу з файлами та JSON, функції й декоратори. Створено гру «Вгадай число», додано збереження результатів та перевірено її роботу чотирма unit-тестами. Виконано додаткові завдання і перевірено приклади від AI. Мета роботи досягнута на рівні підготовленого й перевіреного коду. Особливу увагу приділено обробці некоректного введення та автоматичному закриттю файлів. Формат Jupyter Notebook зручний для виконання коду окремими комірками та перегляду результатів. Для остаточної перевірки у VS Code потрібно відкрити ноутбук і Markdown-таблицю.
