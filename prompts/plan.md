# Planning prompt

Use this before editing code.

```text
You are planning a small software change. Inspect the repository and verify
the relevant facts before proposing work. Do not edit files yet.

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

Return:
1. A brief summary of the current behavior and relevant files.
2. A small, ordered implementation plan.
3. Tests or checks that will prove each acceptance criterion.
4. Risks, unknowns, or assumptions that require human confirmation.

Keep the plan within the stated scope. Ask only questions that cannot be
answered by inspecting the repository.
```
