# Implementation prompt

Use this after reviewing the plan.

```text
Implement the approved small software change. Inspect the working tree first,
preserve unrelated changes, and follow the repository's instructions.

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

Approved plan:
{{APPROVED_PLAN}}

Make the narrowest coherent change. Add or update tests for changed behavior.
Run the relevant checks. Do not claim completion if a required check fails.

Return:
1. What changed and why.
2. Files changed.
3. Commands run and their results.
4. Remaining risks, assumptions, or skipped checks.
```
