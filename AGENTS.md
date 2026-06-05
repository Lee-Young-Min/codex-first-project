# Repository Guidelines

## Project Structure & Module Organization

This project is a simple Python CLI tool. Keep implementation code in `src/`, with CLI entry-point code separated from reusable business logic when possible. Put pytest tests in `tests/`, user-facing documentation in `docs/`, runnable examples in `example/`, and reusable scaffolds or prompt/file templates in `templates/`. The root `README.md` should describe the tool purpose, installation, and common commands once the implementation exists. Codex-related local configuration lives under `.codex/`; do not commit secrets or machine-specific settings there unless they are intentionally shared.

## Build, Test, and Development Commands

Keep all commands runnable from the repository root. When packaging metadata is added, document the exact workflow here and in `README.md`. Prefer these standard Python commands:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
python -m pytest
```

If the project does not yet define package metadata or dev extras, install only the minimal requirements needed for the current task and document any new setup step. For manual CLI checks, prefer running the module or installed console script, for example `python -m <package_name> --help`.

## Coding Style & Naming Conventions

Follow PEP 8 for Python code. Use 4-space indentation, descriptive names, `snake_case` for modules/functions/variables, `PascalCase` for classes, and `UPPER_SNAKE_CASE` for constants. Keep CLI parsing thin and delegate behavior to testable functions. Prefer standard library modules for simple CLI behavior unless an added dependency clearly reduces complexity. Use `kebab-case` for Markdown and template filenames.

If formatters or linters are introduced, add their configuration with the same change and document the commands. Until then, keep formatting consistent, avoid unrelated whitespace churn, and make imports explicit and organized.

## Testing Guidelines

Use pytest for the test suite. Place tests under `tests/` with filenames like `test_cli.py` or `test_<module>.py`. Cover user-visible CLI behavior, argument parsing, exit codes, core transformation logic, and regressions for fixed bugs. Prefer `tmp_path`, `monkeypatch`, and `capsys`/`capfd` fixtures over writing to real user locations or depending on machine-specific state.

Run the full suite with:

```sh
python -m pytest
```

If coverage tooling is added, document the expected threshold here and keep the single-command test workflow intact.

## Commit & Pull Request Guidelines

Use concise, imperative commit messages such as `Add CLI parser` or `Test config loading`. Pull requests should include a short summary, testing performed, linked issues when applicable, and sample CLI output or screenshots for user-facing behavior changes.

## Agent-Specific Instructions

Before editing, inspect existing files and preserve user changes. Keep generated files small and specific, update documentation alongside behavior changes, and avoid adding dependencies until the project has a defined runtime and package manager. When changing CLI behavior, include or update pytest coverage and verify the command-line path manually when practical.
