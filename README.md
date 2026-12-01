# fact-test-project

A throwaway repository for trying fact's hosted factory (`app.sofact.dev`): a tiny Python package, `greeter`, and
fact's `standard` workflow in `.fact/`, on the `local` runner pool.

```
uv sync
uv run pytest
```

## Usage

```python
from greeter import farewell, greet

greet("Ada")     # "Hello, Ada!"
farewell("Ada")  # "Goodbye, Ada!"
```

## Trying fact on it

1. Install the fact GitHub App on this repository.
2. In fact's UI: **New project**, pick this repository; then its **Settings**: **Check GitHub** and **Sync labels**.
3. Open an issue such as the ones below and label it `fact:ready`.

### Sample issues

**Greet several people at once** (`type:feature`, `complexity:trivial`)

> Add `greet_all(names: list[str]) -> str`, joining the greetings with a newline.
>
> ## Acceptance criteria
> - `greet_all(["Ada", "Linus"])` returns `"Hello, Ada!\nHello, Linus!"`.
> - `greet_all([])` returns `""`.
> - Tested in `tests/test_greeter.py`.

**Greet in French** (`type:feature`, `complexity:trivial`)

> Add an optional `lang: str = "en"` to `greet`; `"fr"` gives `"Bonjour, <name> !"`; any other value raises
> `ValueError`.
>
> ## Acceptance criteria
> - `greet("Ada")` is unchanged.
> - `greet("Ada", lang="fr")` returns `"Bonjour, Ada !"`.
> - An unknown language raises `ValueError` naming it.
