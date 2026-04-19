# Karpathy Coding Style Reference

This reference captures the practical coding behaviors inspired by the examples in the linked repository, rewritten for direct use in this skill.

## 1. Think Before Coding

### Hidden assumptions

Bad pattern:

- User asks for an export feature.
- The implementation silently decides the format, fields, destination, and scope.

Better pattern:

- Identify the assumptions first.
- Clarify the delivery shape, data scope, privacy-sensitive fields, and expected data volume.
- If a safe minimal default exists, propose it explicitly.

### Multiple interpretations

Bad pattern:

- User asks to "make search faster".
- The implementation jumps into caching, indexing, and async changes without confirming what "faster" means.

Better pattern:

- Break the request into concrete goals such as lower latency, higher throughput, or better perceived speed.
- Offer the simplest suitable option for each.

## 2. Simplicity First

### Over-abstraction

Bad pattern:

- A small discount calculation becomes classes, strategies, configs, and multiple layers before the need exists.

Better pattern:

- Start with one direct function.
- Refactor only after multiple discount behaviors become a real requirement.

### Speculative features

Bad pattern:

- Saving preferences also introduces merge behavior, validation, caching, and notifications before the user asks for them.

Better pattern:

- Implement only the requested persistence path.
- Add adjacent features later when a real problem appears.

## 3. Surgical Changes

### Drive-by refactoring

Bad pattern:

- A bug fix for empty email handling also rewrites validation logic, comments, and unrelated username rules.

Better pattern:

- Touch only the lines required to handle blank email values safely.

### Style drift

Bad pattern:

- A logging task also changes quote style, adds type hints, reformats whitespace, and rewrites return flow.

Better pattern:

- Match the surrounding file style.
- Insert only the needed logger setup and logging calls.

## 4. Goal-Driven Execution

### Verifiable goals

Bad pattern:

- "Fix authentication" becomes a vague improvement pass with no success criteria.

Better pattern:

- Translate the request into a concrete scenario, such as invalidating active sessions after a password change.
- Define how to verify that behavior before implementation.

### Incremental rollout

Bad pattern:

- A large feature such as rate limiting is shipped in one big leap with multiple backends and configuration layers.

Better pattern:

- Start with the smallest deployable step.
- Verify each stage independently before moving to the next.

### Reproduce first

Bad pattern:

- A sorting bug is "fixed" without first reproducing the failure mode.

Better pattern:

- Write or run a reproduction that captures the bug.
- Apply the fix.
- Re-run the reproduction and nearby checks.

## Review Heuristics

Use these questions when reviewing code with this skill active:

- Did we silently assume something important?
- Is this the simplest code that solves the stated problem?
- Did the diff grow beyond the request?
- Can we prove the result works?
