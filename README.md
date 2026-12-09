# dbos_test_v1

Trying out DBOS as an alternative to Temporal, using the same order flow as
temporal_test_v1 so the approaches are easy to compare. DBOS runs the
workflow in process on top of Postgres instead of a separate server, which
is the main thing I wanted to feel out. Steps are plain functions; a declined
charge returns a failed result instead of throwing, same as the other repos.

## Run it

```bash
pip install -e .
export DBOS_DATABASE_URL="postgres://postgres:postgres@localhost:5432/dbos_test"
python -m orderflow.run_demo
```

## Tests

```bash
pip install -e ".[test]"
pytest
```

The tests cover the step logic directly, no database needed. Running the
workflow itself needs Postgres with the DBOS system tables, see the DBOS
docs for the one time setup.
