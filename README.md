# Vibe Coding Starter

[![Documentation](https://github.com/buihuynhhung/vibe-coding-starter/actions/workflows/docs.yml/badge.svg)](https://github.com/buihuynhhung/vibe-coding-starter/actions/workflows/docs.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A practical, tool-agnostic starter kit for turning a software idea into a
small, tested, reviewable change with an AI coding agent.

Use it with Codex, Claude Code, Cursor, or another coding agent. You do not
need a special model, framework, or prompt library.

**Start here:** copy the project brief, define one bounded task, ask for a
plan, implement the approved change, and verify it with evidence. The kit is
for people who want a repeatable engineering loop—not a one-shot prompt that
hopes an agent builds an entire app correctly.

> If this kit makes an AI-assisted change easier to plan or review, consider
> starring the repository to follow future updates.

## Who this is for

- Developers starting a new project with an AI coding agent.
- Engineering leads who need changes to remain small and reviewable.
- Teams that want prompts and handoff records grounded in repository evidence.
- Learners who want a concrete workflow rather than a list of model-specific
  tricks.

## What you get

- A project brief and task template that state facts, constraints, and
  acceptance criteria.
- Planning, implementation, debugging, and review prompts that work across
  coding-agent tools.
- A small end-to-end Python example with tests.
- An `AGENTS.md` template for durable project instructions.

## Quick start

Clone or download the kit, then copy the three templates you need into the
project where you want an agent to work:

```bash
git clone https://github.com/buihuynhhung/vibe-coding-starter.git
cd vibe-coding-starter

# Read and adapt these files for your own project.
# templates/project-brief.md
# templates/task.md
# templates/AGENTS.md
```

Then follow the 15-minute loop below. To verify the included example from a
clean checkout, run:

```bash
python -m unittest discover -s example -p "test_*.py"
```

## The workflow at a glance

```text
Goal → project context → bounded task → plan → small implementation
     → tests and evidence → human review and handoff
```

Each arrow is intentional: skipping context, acceptance criteria, or review is
where AI-assisted coding becomes unreliable.

## What is vibe coding?

Vibe coding means working with an AI agent to turn an idea into tested code.
The useful version is not "ask for an app and hope." It is a short,
repeatable loop:

1. Define the goal.
2. Give the agent relevant context.
3. Agree on a plan.
4. Implement one small change.
5. Test the result.
6. Review what changed.

The human owns the goal and accepts the result. The agent explores, edits,
and verifies the code.

## Prerequisites

You need:

- a project in Git;
- a coding agent that can read and edit the project;
- a way to run the project's tests or checks; and
- a small task with a clear result.

Start with a clean working tree or create a new branch. Do not give an agent
credentials, production data, or secrets.

## The 15-minute quickstart

### 1. Describe the project

Copy [the project brief](templates/project-brief.md) into your project and
fill in only the facts an agent needs. Include the purpose, important paths,
commands, boundaries, and definition of done.

### 2. Define one task

Fill in [the task template](templates/task.md). Every task uses the same five
fields:

- **Goal**: the result you want;
- **Context**: facts and files that help the agent;
- **Constraints**: rules the change must follow;
- **Non-goals**: work that must stay out of scope; and
- **Acceptance criteria**: observable checks that prove completion.

Write outcomes, not implementation guesses. For example, prefer "reject an
empty email address with a clear message" over "add an `if` on line 42."

### 3. Ask for a plan

Paste your task under [the planning prompt](prompts/plan.md). Ask the agent to
inspect the project before proposing changes. Read the plan and correct any
wrong assumptions.

For a tiny, low-risk task, the plan can be a few bullets. For a change that
affects stored data, authentication, billing, or public APIs, stop and review
the risks before implementation.

### 4. Implement the approved plan

Use [the implementation prompt](prompts/implement.md). The agent should keep
the change narrow, preserve unrelated work, and run relevant checks.

Do not combine feature work, cleanup, and dependency upgrades in one task.
Small changes are easier to inspect and undo.

### 5. Debug with evidence

If a check fails, use [the debugging prompt](prompts/debug.md). Provide the
exact command, expected behavior, actual behavior, and the smallest reliable
reproduction. Avoid asking the agent to guess from "it does not work."

### 6. Review the result

Use [the review prompt](prompts/review.md). Review the diff, test results, and
remaining risks. Commit only after the acceptance criteria pass or any
exception is clearly documented.

## Complete example

The [worked example](example/README.md) follows all six steps for a small
Python change. It includes the original request, planning notes,
implementation, tests, review, and expected handoff.

You can run it with:

```bash
python -m unittest discover -s example -p "test_*.py"
```

The output ends with:

```text
Ran 3 tests

OK
```

## Optional project instructions

For repeated work, copy [the `AGENTS.md` template](templates/AGENTS.md) to the
root of your project. It gives compatible agents durable instructions about
commands, boundaries, style, and verification.

Keep that file factual. Task-specific requirements belong in the task, not in
permanent project instructions.

## Common mistakes

- **The task is too large.** Split it until one person can review the diff in
  one sitting.
- **Context is missing.** Point to relevant files and include exact commands,
  errors, or examples.
- **The request prescribes code too early.** State the behavior first and let
  repository evidence guide the implementation.
- **There are no acceptance criteria.** Add observable checks before asking
  the agent to edit code.
- **Tests are trusted without reading them.** Review both the implementation
  and the assertions.
- **Unrelated cleanup appears in the diff.** Remove it or move it to a separate
  task.
- **The agent claims success without evidence.** Ask for commands run, results,
  and remaining risks.

## A useful handoff

At the end of a task, ask for:

- a short summary of the behavior changed;
- files changed;
- checks run and their results;
- assumptions or limitations; and
- the safest next step, if any.

That record makes the work easy to review, continue, or revert.

## Contributing and license

Contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) and
[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

This project is available under the [MIT License](LICENSE). It is a curated,
rewritten derivative of earlier Vibe Coding resources; see [NOTICE.md](NOTICE.md)
for attribution.
