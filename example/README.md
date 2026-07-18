# Worked example: validate a greeting name

This example shows the expected shape of a complete agent-assisted change.
The final code is in [`greeting.py`](greeting.py), and its regression tests are
in [`test_greeting.py`](test_greeting.py).

## 1. Goal and context

```text
Goal:
Make format_greeting reject empty names and ignore surrounding whitespace.

Context:
The function is in example/greeting.py. Tests use Python unittest. Run them
with: python -m unittest discover -s example -p "test_*.py"

Constraints:
Keep the public function name and return format. Use the Python standard
library only.

Non-goals:
Do not build a command-line interface. Do not add localization.

Acceptance criteria:
- format_greeting("Ada") returns "Hello, Ada!".
- format_greeting("  Ada  ") returns "Hello, Ada!".
- Empty or whitespace-only names raise ValueError with a clear message.
- All tests pass.
```

## 2. Plan

A useful plan for this task is short:

1. Inspect the function and existing tests.
2. Normalize surrounding whitespace.
3. Reject an empty normalized value with `ValueError`.
4. Add tests for normal, padded, and empty inputs.
5. Run the focused test command.

The plan does not add a dependency or redesign the module because neither is
required by the goal.

## 3. Implementation

The implementation uses `name.strip()` once, validates the result, and builds
the greeting from the cleaned name. The tests describe all three acceptance
criteria.

## 4. Verification

Run from the repository root:

```bash
python -m unittest discover -s example -p "test_*.py"
```

The output ends with:

```text
Ran 3 tests

OK
```

## 5. Review

A reviewer should confirm:

- the original function name and normal output are preserved;
- whitespace handling and the error message are tested;
- no dependency or unrelated feature was added; and
- the documented test command passes.

## 6. Expected handoff

```text
Summary: format_greeting now trims names and rejects empty input.
Files changed: example/greeting.py, example/test_greeting.py
Checks: python -m unittest discover -s example -p "test_*.py" — passed (3 tests)
Limitations: input must still be a string; broader type validation was out of scope.
```

To practice, temporarily remove the validation from `greeting.py`, give the
task above to your coding agent with the four prompts, and compare the result.
