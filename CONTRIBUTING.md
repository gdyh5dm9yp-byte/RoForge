# Contributing

Keep this prototype small. Discuss larger changes in an issue before implementation.

1. Fork and clone the repository.
2. Create a Python 3.10+ virtual environment.
3. Run `python -m pip install -e .`.
4. Make a focused change and document any heuristic limitations.
5. Run `python -m unittest discover -s tests -v`.
6. Open a pull request describing the behavior and test results.

Use the standard library for analysis and Rich for rendering. Avoid parsers, AI,
network services, and unrelated features. For detection fixes, include a small
Luau example and a regression assertion. Never submit private scripts or secrets.
Contributions are provided under this repository's MIT License.
