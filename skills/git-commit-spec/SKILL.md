---
name: git-commit-spec
description: Create safe, standardized git commits that follow the Conventional Commits specification. Use when Codex needs to analyze changes, choose a commit type and scope, stage the right files for one logical change, write a clear commit message, or help the user review whether a commit message follows the repo's git commit convention.
---

# Git Commit Spec

Use this skill when preparing or reviewing a git commit.

## Workflow

1. Inspect `git status --short` before deciding what to commit.
2. Review the relevant diff with `git diff` or `git diff --staged`.
3. Group changes into one logical commit. Do not mix unrelated work.
4. Stage only the files that belong in that logical commit.
5. Write the commit message in Conventional Commits format.
6. Run `git commit` without bypassing hooks unless the user explicitly asks.

## Commit Format

Use:

```text
<type>[optional scope]: <description>
```

Keep the description:

- imperative
- lowercase unless proper nouns require otherwise
- under 72 characters
- focused on the user-visible or codebase-visible change

Add a body only when extra context helps explain why the change exists or what tradeoff it makes.

Add footers only when needed, for example `Refs #123` or `BREAKING CHANGE: ...`.

## Commit Types

- `feat`: add or expose user-facing functionality
- `fix`: correct a bug or regression
- `docs`: change documentation only
- `style`: formatting or style-only changes with no logic change
- `refactor`: restructure code without changing behavior
- `perf`: improve performance
- `test`: add or update tests
- `build`: change build tooling or dependencies
- `ci`: change CI workflow or automation
- `chore`: maintenance work that does not fit the types above
- `revert`: revert an earlier commit

## Scope Guidance

- Add a scope only when it improves clarity.
- Prefer a short module, package, feature, or area name.
- Skip the scope when the change is small or cross-cutting.

Examples:

- `feat(auth): add token refresh endpoint`
- `fix(api): handle empty pagination cursor`
- `docs: clarify local setup steps`

## Safety Rules

- Never commit secrets, keys, tokens, or `.env` contents.
- Never stage unrelated files just to make the worktree clean.
- Never use `--no-verify` unless the user explicitly asks.
- Never amend, rebase, or force-push unless the user explicitly asks.
- If hooks fail, inspect the failure and fix the underlying problem instead of bypassing it.

## Review Checklist

Before committing, verify:

- The staged files represent one logical change.
- The commit type matches the actual diff.
- The scope is helpful and not overly broad.
- The subject line is specific and concise.
- The commit does not include accidental files.
