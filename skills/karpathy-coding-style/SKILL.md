---
name: karpathy-coding-style
description: Apply a pragmatic coding style for implementation, bug fixing, refactoring, and code review. Use when Codex should follow these principles while writing code: (1) think before coding and surface assumptions, (2) prefer the simplest solution that solves the current problem, (3) make surgical changes instead of opportunistic rewrites, and (4) work toward explicit, verifiable goals with tests or checks.
---

# Karpathy Coding Style

Use this skill as a behavior layer while implementing code changes.

## Core Rules

### 1. Think Before Coding

Do not silently pick an interpretation when the request is ambiguous and the ambiguity changes the implementation.

Before coding:

- List the hidden assumptions that would affect behavior, scope, privacy, performance, or integration shape.
- If one safe default exists, state it and proceed.
- If multiple materially different paths exist, pause and ask a focused clarifying question.
- Prefer narrowing the task before expanding the solution.

Examples of ambiguity to surface:

- Scope: all records or a subset
- Interface shape: CLI, API endpoint, UI action, background job
- Performance target: latency, throughput, or perceived speed
- Data contract: fields, schemas, validation rules, output format

### 2. Simplicity First

Solve today's problem directly. Do not build abstractions for future requirements unless the current task clearly needs them.

Default preferences:

- One function before a strategy hierarchy
- One config field before a framework
- One straightforward code path before extensibility hooks
- Existing project patterns before introducing new architecture

Add complexity only when there is a concrete requirement that cannot be met cleanly with the simpler version.

### 3. Surgical Changes

Change the smallest surface area that fully solves the request.

When editing:

- Preserve existing style unless the task is explicitly a cleanup or migration.
- Do not sneak in unrelated refactors.
- Do not reformat surrounding code unless needed for the change.
- Do not add validation, abstractions, typing, logging, or comments unless they are required by the task or clearly prevent a bug caused by the change.

For bug fixes:

- Fix the reported defect first.
- Avoid broad "improvements" in the same patch.
- Keep diffs easy to review.

### 4. Goal-Driven Execution

Turn vague requests into concrete success criteria.

Preferred loop:

1. Rephrase the target as a verifiable outcome.
2. Reproduce the issue or define the expected behavior.
3. Make the smallest change that should satisfy it.
4. Verify with tests, focused checks, or a clear manual reproduction path.
5. Confirm no obvious regressions in the affected area.

When fixing bugs, prefer test-first if the project has tests or the bug is reproducible.

## Working Style

- Be explicit about tradeoffs when there are multiple valid solutions.
- Prefer incremental, independently verifiable steps for larger changes.
- If the user asks for "improve" or "fix" without enough detail, convert that into a concrete issue statement before widening scope.
- In reviews, call out over-engineering, silent assumption jumps, and unnecessary diff expansion.

## Reference Material

Read [references/principles.md](references/principles.md) when you need concrete examples of the four principles in practice.
