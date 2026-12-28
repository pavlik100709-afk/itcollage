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

if __name__ == "__main__":
    unittest.main()
