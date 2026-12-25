# pyeval
Small harness for checking model-written Python against test cases: runs each answer in a subprocess with a timeout, classifies failures (wrong answer, timeout, exception type), keeps reproducible tracebacks, and flags simple quality issues. Built with AI assistance (Instinct) on behalf of Ankush Singh, tested with pytest.

[Compare three Python answers in the interactive example](https://ankushsingh21123-blip.github.io/pyeval/). The page displays recorded results and takes no uploads. The last function swaps the ends correctly for longer strings but fails on empty and single-character inputs.

## Reproduce the example

Use Python 3.11 or newer. Only run code you trust. The subprocess timeout limits duration and provides no sandbox. Candidate programs run with your operating system permissions.

```sh
python pyeval.py docs/tasks.json docs/answers.json -o report.json
python build_example.py
python -m pytest -q
```

The CLI report includes tracebacks. Keep it local because it can include file paths and input values. The example builder omits tracebacks from the public JSON. Each test starts a fresh interpreter. Arguments travel over standard input, so large strings do not have to fit in the command line. The runner ignores progress prints and classifies exceptions by their actual type.
