# RAG With Sources

![A question finds one line in a handbook, and the answer points back to that line](docs/cover.jpg)

Ask your documents a question and get an answer that shows exactly where it came from. If the answer isn't there, it says so.

This idea is called RAG: find the right passages first, then let the AI answer from those only. Plain Python, nothing to install.

```bash
python answer.py "How long can I keep a headset?"
```

```text
How long can I keep a headset?
You can keep a headset for 7 days. [1]
  [1] borrowing.md, line 4
```

Without a key it shows the best passage as it is. Set `GEMINI_API_KEY` ([get one here](https://aistudio.google.com/apikey)) and a model writes the answer from the passages.

```mermaid
flowchart LR
    Q[Question] --> S[Find the best passages]
    S -- nothing found --> N[Say so]
    S --> M[Model answers from them]
    M --> C{Sources real?}
    C -- yes --> A[Show answer and sources]
    C -- no --> N
```

## Three rules that keep it honest

1. **Nothing found, nothing asked.** The model never gets the chance to guess.
2. **No source, no answer.** A reply without a source number is not shown.
3. **Made-up sources are caught.** If there are three passages and it cites number 9, the answer is dropped.

These rules check that a source exists, not that the model understood it. For anything important, read the source.

## Use your own documents

Put `.md` files in `handbook/`, one fact per line. Then add real questions and the lines that answer them to [questions.json](questions.json), and run the tests. Now you can measure your search instead of guessing.

## Where it fails

The search matches words, not meaning. Ask "Can I bring my dog?" and it finds "You can bring one guest", because both say "bring". Searching by meaning helps: see `7_meaning.py` in [Gemini API Examples](https://github.com/chhavi-gg/gemini-api-examples).

## Check your changes

```bash
python -m unittest
```

[MIT licence](LICENSE)
