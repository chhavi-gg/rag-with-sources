"""Finds the passages that best match a question. This is BM25, a well-known keyword search."""
import math
import re
from collections import Counter
from pathlib import Path

COMMON = set("a an and need are as at be before by can do does for from how i if in is it its long many much my of on one or "
             "should that the there this to what when where which who will with you your".split())


def words(text):
    """Lower-case words without common ones. "books" and "book" count as the same word."""
    return [word[:-1] if word.endswith("s") and len(word) > 3 else word
            for word in re.findall(r"\w+", text.lower()) if word not in COMMON]


def load(folder):
    """One passage per line, with its file, heading and line number, so an answer can point to it."""
    passages = []
    for path in sorted(Path(folder).glob("*.md")):
        heading = ""
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if line.startswith("#"):
                heading = line.strip("# ")
            elif line.strip():
                passages.append({"file": path.name, "line": number, "heading": heading, "text": line.strip()})
    return passages


def search(question, passages, most=3):
    """Returns (score, passage) pairs, best first. Passages with no shared word are left out."""
    documents = [Counter(words(f"{p['heading']} {p['text']}")) for p in passages]
    average = sum(sum(d.values()) for d in documents) / len(documents)

    def score(document):
        total = 0
        for word in set(words(question)):
            count, having = document[word], sum(word in d for d in documents)
            rarity = math.log(1 + (len(documents) - having + 0.5) / (having + 0.5))
            total += rarity * count * 2.2 / (count + 1.2 * (0.25 + 0.75 * sum(document.values()) / average))
        return total

    ranked = sorted(((score(d), p) for d, p in zip(documents, passages)), key=lambda pair: -pair[0])
    return [(value, passage) for value, passage in ranked[:most] if value > 0]
