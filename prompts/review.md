# Review prompt

Use this after implementation and before committing or merging.

```text
Review the current change as a careful maintainer. Inspect the diff and the
surrounding code. Do not modify files unless explicitly asked after the review.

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

Implementation summary and test evidence:
{{IMPLEMENTATION_EVIDENCE}}

Check correctness, regressions, security, data handling, edge cases, test
quality, and scope. Confirm each acceptance criterion with evidence.

Report findings in severity order and point to exact files or lines. If there
are no findings, say so and list any residual risks or unverified assumptions.
End with a clear verdict: ready to merge, ready after fixes, or not ready.
```
