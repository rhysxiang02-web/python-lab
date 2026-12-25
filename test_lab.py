import unittest
from unittest.mock import patch
from streamlit.testing.v1 import AppTest
from cards import Card, hand_value, new_deck
from game import play, main


class Currency(unittest.TestCase):
    def test_examples(self):
        for file in ["app.py", "app_ai_extended.py"]:
            for amount, source, target, expected in [
                (100.0, "USD", "EUR", "92.00 EUR"),
                (92.0, "EUR", "USD", "100.00 USD"),
                (0.0, "USD", "EUR", "0.00 EUR"),
            ]:
                with self.subTest(file=file, amount=amount):
                    ui = AppTest.from_file(file).run()
                    ui.number_input[0].set_value(amount)
                    ui.selectbox[0].select(source)
                    ui.selectbox[1].select(target)
                    ui.run()
                    self.assertFalse(ui.exception)
                    self.assertEqual(ui.metric[0].value, expected)

    def test_swap(self):
        ui = AppTest.from_file("app_ai_extended.py").run()
        ui.number_input[0].set_value(92.0).run()
        ui.button[0].click().run()
        self.assertEqual([x.value for x in ui.selectbox], ["EUR", "USD"])
        self.assertEqual(ui.metric[0].value, "100.00 USD")
        ui.button[0].click().run()
        self.assertEqual(ui.metric[0].value, "84.64 EUR")


class Cards(unittest.TestCase):
    def test_deck(self):
        self.assertEqual(len(set(map(str, new_deck()))), 52)

    def test_aces(self):
        for ranks, expected in [("A9", 20), ("A95", 15), ("AA9", 21), ("AA99", 20)]:
            self.assertEqual(hand_value([Card(x, "♠") for x in ranks]), expected)

    def test_rounds(self):
        for ranks, keys, expected in [
            ("K9Q8", "s", "胜"),
            ("K8Q9", "s", "负"),
            ("K8Q97", "h", "负"),
            ("K8Q8", "xs", "平"),
            ("K8Q68", "s", "胜"),
            ("A9K7", "s", "胜"),
            ("AKQ7", "", "胜"),
        ]:
            with self.subTest(ranks=ranks):
                output = []
                actions = iter(keys)
                result = play(
                    [Card(r, "♣") for r in reversed(ranks)],
                    lambda _: next(actions),
                    output.append,
                )
                self.assertEqual(result, expected)
                if "x" in keys:
                    self.assertIn("请输入 h 或 s。", output)
                if keys == "h":
                    self.assertIn("你爆牌了。", output)

    def test_scoreboard(self):
        with (
            patch("game.play", side_effect=["胜", "平"]),
            patch("builtins.input", side_effect=["y", "n"]),
            patch("builtins.print") as log,
        ):
            main()
            self.assertEqual(log.call_args.args[-1], {"胜": 1, "平": 1, "负": 0})
