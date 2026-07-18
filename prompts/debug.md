# Debugging prompt

Use this when behavior or a check does not match expectations.

```text
Diagnose and fix a reproducible software problem. Start from evidence, find
the root cause, and avoid unrelated refactoring.

Goal:
{{GOAL}}

Context:
{{CONTEXT}}

Constraints:
{{CONSTRAINTS}}

Non-goals:
{{NON_GOALS}}

Acceptance criteria:
{{ACCEPTANCE_CRITERIA}}

Expected behavior:
{{EXPECTED_BEHAVIOR}}

Actual behavior and exact error:
{{ACTUAL_BEHAVIOR}}

Minimal reproduction or failing command:
{{REPRODUCTION}}

First reproduce the problem. Explain the root cause, make the smallest safe
fix, and add a regression test when practical. Run the failing command again
plus any nearby relevant checks.

Return:
1. Root cause.
2. Fix made.
3. Regression coverage.
4. Commands run and their results.
5. Remaining uncertainty.
```
