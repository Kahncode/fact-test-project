# fact-test-project

A throwaway Python package that fact (`Kahncode/fact`) works on, to test the hosted factory end to end. Keep changes
small and plain.

- Python 3.12+, uv. Code in `src/greeter/`, tests in `tests/`.
- Install: `uv sync`. Lint: `uv run ruff check .` and `uv run ruff format --check .`. Test: `uv run pytest`.
- Tests go in the same commit as the code they test. Commit messages follow Conventional Commits.
- `.fact/` holds fact's config for this project (`.fact/project.yaml`, the `standard` workflow, its prompts); the
  skills the prompts name are in `.agents/skills/`.
