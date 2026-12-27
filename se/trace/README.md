# reqtrace

Checks that every requirement marked for testing has a linked test, and that no tag points to a requirement that does not exist.

Requires Python 3 and `pyyaml`.

```bash
python se/trace/reqtrace.py --root . --req docs/requirements/req.yaml --csv matrix.csv
cd se/trace && python -m unittest test_reqtrace -v
```

Requirement format:

```yaml
- id: REQ-ABC-001
  level: high            # high | low | derived
  text: "The tool shall ..."
  verification: test     # test | analysis | inspection | demonstration
  source: where it comes from
  owner: optional
  rationale: optional
  threshold: optional
```

Link code with `@req REQ-ABC-001` and tests with `@test REQ-ABC-001` in a comment.
Exit codes: 0 no gaps, 1 gaps, 2 invalid input. A linked test is not proof that the test passes.

Adapted from the author's embedded flight software course (chapter B12). No requirements are defined in this project yet.
