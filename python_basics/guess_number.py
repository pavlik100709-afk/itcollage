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

if __name__ == "__main__":
    name = input("Введіть ім'я: ").strip() or "Гравець"
    play_game(name, path=Path(__file__).with_name("results.json"))
