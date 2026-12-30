---
name: repo-engineering-workflow
description: Safely inspect, modify, test, and review code in any local Git repository. Use for feature implementation, bug fixes, refactoring, testing, and code review. Do not use for general questions unrelated to repository work.
---

# Repository Engineering Workflow

Follow all applicable `AGENTS.md` instructions before beginning work.

## Choose the scope

- For a review, inspect without editing unless fixes were requested. Lead with actionable findings ordered by impact, including the affected location, failure scenario and supporting evidence. If there are no findings, state the limits of verification.
- For a change, extract the authorized outcome, acceptance criteria and invariants from the request, repository rules and any existing design or research. Reuse decisions already made.
- Investigate uncertainty that could change the approach. Use `empirical-research` if available for contested claims. For a requested design brief, use `design-two-pager` if available. Keep routine work direct. No companion skill is required.

## Before editing

1. Determine the repository root.
2. Read the root and applicable nested `AGENTS.md` files.
3. Run `git status --short`.
4. Inspect the repository structure and relevant documentation.
5. Detect the existing language, framework, package manager, build system,
   formatter, linter, and test framework.
6. Inspect CI configuration to identify required validation commands.

For a defect, reproduce the failure or identify the smallest regression case first. For a performance change, capture a comparable baseline. Record pre-existing failures separately. Inspect side effects before running scripts, especially operations against external services or persistent data.

Do not replace an existing package manager or build system unless explicitly
asked.

## While editing

1. Preserve unrelated user changes.
2. Make the smallest coherent change that solves the requested problem.
3. Follow existing architecture, naming, formatting, and error-handling
   conventions.
4. Do not introduce production dependencies unless necessary.
5. Do not modify generated files unless the repository workflow requires it.
6. Never expose, print, copy, or commit secrets.
7. Never commit, push, force-push, reset, delete branches, or rewrite history
   unless explicitly requested.

## Validation

After making changes:

1. Run the relevant formatter.
2. Run the relevant linter or static analysis.
3. Run focused tests for the changed code.
4. Run broader tests when practical.
5. Run the build or type checker when applicable.
6. Compare results with the acceptance criteria and original failure or baseline. Check a relevant failure path and preserve regression coverage where practical.
7. Review the final diff and working tree, including new files, for accidental or unrelated changes.

Do not claim a command passed unless it was actually executed successfully.

## Final response

For implementation, report the following concisely. For a review, include the applicable verification details after the findings.

- What changed
- Files changed
- Validation commands executed
- Test and build results
- Anything not verified
- Remaining risks or follow-up work

## Credits

Special thanks to **Mephsito23** for inspiring this repository engineering workflow.
