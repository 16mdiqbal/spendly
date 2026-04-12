---
description: Mark a Spendly step complete — merge cleanup, pull main, tick roadmap
argument-hint: "Step number e.g. 3"
allowed-tools: Read, Write, Grep, Bash(git:*)
---

You are wrapping up a completed Spendly feature step.

User input: $ARGUMENTS

## Step 1 — Parse the arguments
From $ARGUMENTS extract `step_number` and zero-pad it to 2 digits (e.g. 3 → 03).
If no argument is given, detect the current branch name with `git branch --show-current`,
extract the step number from the spec file in `.claude/specs/` that matches the feature,
or ask the user to provide the step number before continuing.

## Step 2 — Confirm the step has a spec
Check that `.claude/specs/<step_number>-*.md` exists.
If it does not, warn the user and stop — only steps with a spec can be completed.

## Step 3 — Confirm the branch is merged
Run `git branch --merged main` and check that the current feature branch appears in the output.
If the branch is NOT merged into main, stop immediately and tell the user:
"Branch is not merged into main yet. Merge or create a PR before running /feature-complete."
DO NOT delete any branch that is not merged.

## Step 4 — Switch to main and pull latest
Run:
```
git checkout main
```
Then check if a remote named `origin` exists by running `git remote`.
If `origin` is listed, also run `git pull origin main`.
If no remote exists, skip the pull and continue.

## Step 5 — Delete the feature branch locally
Identify the feature branch name from Step 3.
Run:
```
git branch -d <branch_name>
```
Use `-d` (safe delete) — never `-D`. If `-d` fails, report the error and stop.

## Step 6 — Tick the roadmap in CLAUDE.md
Read `CLAUDE.md` and find the line in `## Roadmap` that matches `Step <step_number>`.
Change `- [ ]` to `- [x]` for that line only. Save the file.

Example — before:
```
- [ ] Step 03 — Login & logout (login POST handler, session management, logout clears session)
```
After:
```
- [x] Step 03 — Login & logout (login POST handler, session management, logout clears session)
```

## Step 7 — Identify the next step
Read `CLAUDE.md` `## Roadmap` and find the first line still marked `- [ ]`.
That is the next step.

## Step 8 — Report to the user
Print a summary in this exact format:

```
Step <step_number> complete.

Deleted:   <branch_name>
Roadmap:   CLAUDE.md updated

Next step: Step <next_step_number> — <next_step_title>
Run: /create-spec <next_step_number> <next_step_slug>
```
