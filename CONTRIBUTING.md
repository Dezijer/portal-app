# Contributing to ODOCUST Academic Portal Monitor

Welcome! Most core modules (`engine/`, `core/`, `notifier/`, and `dashboard/`) are designed to be **100% testable offline** using Python 3 and synthetic fixtures—you do **not** need a university portal account, WhatsApp API key, or Gemini API key to contribute.

## Quick offline test check

From the repository root, you can run stdlib-only unit tests immediately:

```sh
python -m unittest -v test_grade_boundaries test_reminders
```

To run the full test suite (including HTML extraction, SQLite persistence, and FastAPI endpoints), install `requirements.txt` in a virtual environment and run:

```sh
pip install -r requirements.txt openpyxl
python -m unittest discover -s . -p "test*.py" -v
```

## Picking an issue to work on

1. Browse open issues labeled [`good first issue`](https://github.com/haseeb786-code/portal-app/labels/good%20first%20issue) or [`help wanted`](https://github.com/haseeb786-code/portal-app/labels/help%20wanted).
2. Check existing open pull requests first so you don't duplicate someone else's work.
3. Each issue includes a self-contained **Reproduce offline** snippet and clear acceptance criteria.

## Sending a pull request

1. Fork the repository, create a focused topic branch (one issue per PR), and write a failing unit test first.
2. Implement the fix cleanly with minimal unrelated churn and confirm all unit tests pass locally.
3. Open a pull request referencing the issue (`Fixes #<number>`), showing the before/after output and exact test commands you ran.

## Privacy & Security Rule

Never include real student records, portal screenshots, session cookies, `.env` files, phone numbers, or local `.db` databases in issues, commits, or test fixtures. Always use synthetic example data.

## License

By contributing, you agree that your contributions will be licensed under the project's [MIT License](LICENSE).
