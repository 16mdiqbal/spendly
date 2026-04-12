---
description: Create a spec file and feature branch for the next Spendly step
argument-hint: "Step number and feature name e.g. 2 registration"
allowed-tools: Read, Write, Glob, Grep, Bash(git:*)
---

You are a senior developer spinning up a new feature for the
Spendly expense tracker. Always follow the rules in CLAUDE.md.

User input: $ARGUMENTS

## Step 1 — Check working directory is clean
Run `git status` and check for uncommitted, unstaged, or
untracked files. If any exist, stop immediately and tell
the user to commit or stash changes before proceeding.
DO NOT CONTINUE until the working directory is clean.

## Step 2 — Parse the arguments
From $ARGUMENTS extract:

1. `step_number` — zero-padded to 2 digits: 2 → 02, 11 → 11

2. `feature_title` — human readable title in Title Case
   - Example: "Registration" or "Login and Logout"

3. `feature_slug` — git and file safe slug
   - Lowercase, kebab-case
   - Only a-z, 0-9 and -
   - Maximum 40 characters
   - Example: registration, login-logout

4. `branch_name` — format: `feature/<feature_slug>`
   - Example: `feature/registration`

If you cannot infer these from $ARGUMENTS, ask the user
to clarify before proceeding.

## Step 3 — Check branch name is not taken
Run `git branch` to list existing branches.
If `branch_name` is already taken, append a number:
`feature/registration-01`, `feature/registration-02` etc.

## Step 4 — Switch to main and pull latest
Run:
```
git checkout main
```
Then check if a remote named `origin` exists by running `git remote`.
If `origin` is listed, also run `git pull origin main`.
If no remote exists, skip the pull and continue.

## Step 5 — Create and switch to the feature branch
Run:
```
git checkout -b <branch_name>
```

## Step 6 — Research the codebase
Read these files before writing the spec:
- `CLAUDE.md` — roadmap, conventions, schema
- `app.py` — existing routes and structure
- `database/db.py` — existing schema and functions
- `static/css/style.css` — available CSS variables and design tokens
- All files in `.claude/specs/` — avoid duplicating existing specs
- Run `Glob templates/**` — list all existing templates

Check `.claude/specs/` for a file matching `<step_number>-*.md`.
If one already exists, warn the user that this step already has a spec
and stop.

Use `Grep` as needed — e.g. search for `session`, existing route
patterns, or CSS variable usage — to inform the spec accurately.

## Step 7 — Write the spec
Generate a spec document with this exact numbered structure.
Use markdown tables for schema sections. Mark optional sections
with "(if applicable)" and omit them only if genuinely not relevant.

---
# Spec: <feature_title>

## 1. Overview
One paragraph describing what this feature does and why
it exists at this stage of the Spendly roadmap.

## 2. Depends on
Which previous steps this feature requires to be complete.

## 3. Routes
Every new route needed:
- `METHOD /path` — description — access level (public/logged-in)

If no new routes: state "No new routes".

## 4. Database changes
Any new tables, columns, or constraints needed.
Use a markdown table per table:

| Column | Type | Constraints |
|--------|------|-------------|

Always verify against `database/db.py` before writing this.
If none: state "No database changes".

## 5. Constants / enums (if applicable)
Fixed lists or enum values the implementation must use exactly
(e.g. allowed category values, status codes).
Omit this section if there are no fixed values.

## 6. Templates
- **Create:** list new templates with their path
- **Modify:** list existing templates and what changes

## 7. Files to change
Every file that will be modified.

## 8. Files to create
Every new file that will be created.

## 9. New dependencies
Any new pip packages. If none: state "No new dependencies".

## 10. Rules for implementation
Specific constraints Claude must follow. Always include:
- No SQLAlchemy or ORMs — raw `sqlite3` only
- Parameterised queries only — no string formatting in SQL
- Passwords hashed with `werkzeug.security` (`generate_password_hash` / `check_password_hash`)
- Use CSS variables — never hardcode hex values or font names
- All templates extend `base.html`
- Currency is always ₹ (Indian Rupee) — never use `$` or other symbols
- Use `flask.session` for auth state — check `session.get('user_id')` to gate protected routes
- Redirect unauthenticated users to `/login` with `flask.redirect`

## 11. Expected behavior (if applicable)
Per-function or per-route description of what correct behavior
looks like at runtime. Include success paths and edge cases.
Omit this section if the routes/functions are straightforward.

## 12. Error handling expectations (if applicable)
What constraint violations or invalid inputs should raise errors,
and what the user-facing response should be.
Omit this section if there is nothing non-obvious to call out.

## 13. Definition of done
A specific testable checklist using `- [ ]` items. Each item must be
something that can be verified by running the app manually.
---

## Step 8 — Save the spec
Save to: `.claude/specs/<step_number>-<feature_slug>.md`

## Step 9 — Report to the user
Print a short summary in this exact format:
```
Branch:    <branch_name>
Spec file: .claude/specs/<step_number>-<feature_slug>.md
Title:     <feature_title>
```

Then tell the user:
"Review the spec at `.claude/specs/<step_number>-<feature_slug>.md`
then enter Plan Mode with Shift+Tab twice to begin implementation."

Do not print the full spec in chat unless explicitly asked.
