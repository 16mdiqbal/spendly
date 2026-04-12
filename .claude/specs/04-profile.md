# Spec: Profile

## 1. Overview
Step 04 adds a profile page where logged-in users can view and update their account
details — name, email, and password. This is the first protected route in Spendly;
it establishes the pattern of gating pages behind session auth. The navbar already
shows the user's name (from `inject_current_user`), so keeping that data editable
is essential before any personalised features (dashboard, expenses) are built.

## 2. Depends on
- Step 01 — `users` table and `get_db` helper
- Step 02 — User registration (creates accounts)
- Step 03 — Login/logout (session management)

## 3. Routes
- `GET /profile` — Render the profile page with current user data — logged-in only
- `POST /profile` — Process profile update (name, email, password) — logged-in only

## 4. Database changes
No new tables or columns. All data lives in the existing `users` table:

| Column | Type | Constraints |
|--------|------|-------------|
| id | INTEGER | PRIMARY KEY AUTOINCREMENT |
| name | TEXT | NOT NULL |
| email | TEXT | NOT NULL UNIQUE |
| password_hash | TEXT | NOT NULL |
| created_at | TEXT | NOT NULL DEFAULT (datetime('now')) |

## 5. Constants / enums (if applicable)
None.

## 6. Templates
- **Create:** `templates/profile.html` — profile view and edit form

## 7. Files to change
- `app.py` — replace the `/profile` stub with a full GET/POST handler

## 8. Files to create
- `templates/profile.html`

## 9. New dependencies
No new dependencies.

## 10. Rules for implementation
- No SQLAlchemy or ORMs — raw `sqlite3` only
- Parameterised queries only — no string formatting in SQL
- Passwords hashed with `werkzeug.security` (`generate_password_hash` / `check_password_hash`)
- Use CSS variables — never hardcode hex values or font names
- All templates extend `base.html`
- Currency is always ₹ (Indian Rupee) — never use `$` or other symbols
- Use `flask.session` for auth state — check `session.get('user_id')` to gate the route
- Redirect unauthenticated users to `/login` with `flask.redirect`
- The route function must handle both GET and POST via `request.method`

## 11. Expected behavior

### `GET /profile`
1. If `session.get('user_id')` is falsy, redirect to `/login`.
2. Fetch the full user row (`id`, `name`, `email`, `created_at`) from `users` by `session['user_id']`.
3. Render `profile.html`, passing the user row as context.
4. The form pre-fills name and email from the DB. Password fields are blank.

### `POST /profile`
The form has three independent sections, but they are submitted together. Apply
changes only where the user has provided new values:

**Name update:** if `name` field is non-empty and differs from current, UPDATE it.

**Email update:** if `email` field is non-empty and differs from current:
- Check that no other user already holds that email. If taken, re-render with an error.
- Otherwise UPDATE.

**Password update:** only if `new_password` is non-empty:
- `current_password` must be provided and must match the stored hash. If not, re-render with an error.
- `new_password` must be ≥ 8 characters. If not, re-render with an error.
- `confirm_password` must match `new_password`. If not, re-render with an error.
- If all checks pass, hash and UPDATE `password_hash`.

On success (any field changed): re-render `profile.html` with a `success` flash message
(passed as a template variable). Do **not** redirect — re-render so the form shows
updated values.

If nothing changed: re-render with an informational message "No changes made."

## 12. Error handling expectations
| Scenario | User-facing response |
|----------|----------------------|
| Not logged in | Redirect to `/login` |
| Email already taken by another user | Re-render with error: "That email is already in use." |
| `current_password` missing when `new_password` provided | Re-render with error: "Enter your current password to set a new one." |
| `current_password` incorrect | Re-render with error: "Current password is incorrect." |
| `new_password` < 8 characters | Re-render with error: "New password must be at least 8 characters." |
| `new_password` ≠ `confirm_password` | Re-render with error: "New passwords do not match." |

All errors preserve name and email field values so the user doesn't retype them.

## 13. Definition of done
- [ ] Visiting `/profile` while logged out redirects to `/login`
- [ ] Visiting `/profile` while logged in renders the page with the user's name and email pre-filled
- [ ] Submitting the form with a new name updates the name shown in the navbar immediately
- [ ] Submitting the form with an email already used by another account shows an error
- [ ] Submitting a new password without providing the current password shows an error
- [ ] Submitting a wrong current password shows an error
- [ ] Submitting a valid password change logs the user in with the new password on next login
- [ ] Submitting with no changes shows "No changes made."
- [ ] A successful update shows a success message on the same page
- [ ] All form inputs retain their values after a validation error (except password fields)
