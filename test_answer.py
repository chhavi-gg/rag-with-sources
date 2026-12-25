import json
import unittest
from pathlib import Path

from answer import NOT_FOUND, answer
from search import load, search

HERE = Path(__file__).parent
PASSAGES = load(HERE / "handbook")


class AnswerTest(unittest.TestCase):
    def test_search_finds_the_right_line(self):
        for case in json.loads((HERE / "questions.json").read_text(encoding="utf-8")):
            found = search(case["question"], PASSAGES)
            best = (found[0][1]["file"], found[0][1]["line"]) if found else (None, None)
            self.assertEqual(best, (case["file"], case["line"]), case["question"])

    def test_model_is_not_asked_when_nothing_matches(self):
        self.assertEqual(answer("Who won the cricket match?", PASSAGES, lambda prompt: self.fail("asked")), (NOT_FOUND, []))

    def test_sources_match_the_numbers(self):
        text, sources = answer("How long can I keep a headset?", PASSAGES, lambda prompt: "Seven days [1].")
        self.assertEqual((text, sources[0]["file"], sources[0]["line"]), ("Seven days [1].", "borrowing.md", 4))

    def test_answers_without_a_real_source_are_refused(self):
        for reply in ["Seven days.", "Seven days [9].", "Seven days [0].", NOT_FOUND]:
            self.assertEqual(answer("How long can I keep a headset?", PASSAGES, lambda prompt: reply), (NOT_FOUND, []), reply)


if __name__ == "__main__":
    unittest.main()
