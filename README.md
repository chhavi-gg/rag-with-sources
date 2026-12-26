# RAG With Sources

![Find lines, check the source is real, then answer or say so](docs/cover.jpg)

Ask your documents a question and get an answer that shows exactly where it came from. If the answer isn't there, it says so.

| Before you start | |
| --- | --- |
| **Who it's for** | People who want AI to answer from their own documents |
| **Know first** | Simple Python. [Python for AI](https://github.com/chhavi-gg/python-for-ai-step-by-step) covers the idea |
| **Why it matters** | An AI that sounds sure and is wrong does harm. Showing the line it used lets people check |
| **At the end** | A helper that answers from your files, shows its source, or says it can't find the answer |
| **Time and cost** | About 2 hours, free without a key |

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

## Three rules that keep it honest

1. **Nothing found, nothing asked.** The model never gets the chance to guess.
2. **No source, no answer.** A reply without a source number is not shown.
3. **Made-up sources are caught.** If there are three passages and it cites number 9, the answer is dropped.

These rules check that a source exists, not that the model understood it. For anything important, read the source.

## Use your own documents

Put `.md` files in `handbook/`, one fact per line. Then add real questions and the lines that answer them to [questions.json](questions.json), and run the tests. Now you can measure your search instead of guessing.

## Where it fails

The search matches words, not meaning. Ask "Can I bring my dog?" and it finds "You can bring one guest", because both say "bring". Searching by meaning helps: see `7_meaning.py` in [Gemini API Examples](https://github.com/chhavi-gg/gemini-api-examples).

## Three ideas to try

- **Easy:** Replace the notes with five pages of your own.
- **Medium:** Write ten questions, including three it should refuse, and count how many it gets right.
- **Harder:** Put it on a real handbook, find the questions it fails, and improve the search until it passes.

## Where this is used at work

Company help desks, legal search and student services all need answers from their own documents. It is one of the most common AI projects at work.

## Next step

Measure it properly with [Agent Evals](https://github.com/chhavi-gg/agent-evals), or see the whole route in [the AI path](https://github.com/chhavi-gg/agentic-ai-learning-path).

## Check your changes

```bash
python -m unittest
```

[MIT licence](LICENSE)
