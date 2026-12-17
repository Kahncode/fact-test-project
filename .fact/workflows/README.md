# Workflows

`standard.py` is fact's own reference workflow (copied from `Kahncode/fact`'s `.fact/workflows/`), with no sandbox, as
this project runs on the `local` pool: implement, lint and test with fixes, review, learn, then open the PR, fix CI,
classify and merge. `standard.yaml` holds its settings; `.fact/hooks/route.py` sends every task to it.
`python -m fact.sdk.check .fact` checks them.
