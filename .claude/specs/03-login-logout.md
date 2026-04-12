# Spec: Login and Logout

## 1. Overview
This step implements the POST handler for `/login` and the `/logout` route. Users can submit their email and password to authenticate; on success, `session["user_id"]` is set and they are redirected to the landing page. Logout clears the session and redirects to `/login`. This is the gate that makes all future protected routes (profile, dashboard, expenses) possible.

## 2. Depends on
- Step 01 — Database setup (`users` table must exist)
- Step 02 — Registration (users must be able to create accounts before logging in)

## 3. Routes
- `POST /login` — validates credentials, sets session on success — public
- `GET /logout` — clears session, redirects to `/login` — public (no auth check needed)

## 4. Database changes
No database changes.

## 5. Constants / enums (if applicable)
No fixed constants.

## 6. Templates
- **Modify:** `templates/login.html` — already renders an `error` variable; no structural changes needed. The form's `action="/login"` and `method="POST"` are already in place.

## 7. Files to change
- `app.py` — add POST branch to `login()`, implement `logout()`

## 8. Files to create
No new files.

## 9. New dependencies
No new dependencies.

## 10. Rules for implementation
- No SQLAlchemy or ORMs — raw `sqlite3` only
- Parameterised queries only — no string formatting in SQL
- Passwords verified with `werkzeug.security.check_password_hash` — never compare plain text
- Use CSS variables — never hardcode hex values or font names
- All templates extend `base.html`
- Currency is always ₹ (Indian Rupee) — never use `$` or other symbols
- Use `flask.session` for auth state — set `session["user_id"]` on login, call `session.clear()` on logout
- Redirect unauthenticated users to `/login` with `flask.redirect`
- Import `check_password_hash` from `werkzeug.security` (it is not yet imported in `app.py`)

## 11. Expected behavior

### `POST /login`
1. Read `email` and `password` from `request.form`; strip whitespace from email.
2. If either field is empty, re-render `login.html` with `error="All fields are required."`.
3. Query `users` by email. If no row found, re-render `login.html` with `error="Invalid email or password."` (do not reveal which field is wrong).
4. Call `check_password_hash(row["password_hash"], password)`. If it returns `False`, re-render `login.html` with the same generic error message.
5. On success: set `session["user_id"] = row["id"]` and redirect to `url_for("landing")`.
6. Always close the DB connection before returning.

### `GET /logout`
1. Call `session.clear()`.
2. Redirect to `url_for("login")`.

## 12. Error handling expectations
- Use a single generic error message `"Invalid email or password."` for both "email not found" and "wrong password" — never distinguish between them to avoid user enumeration.
- Empty field validation should re-populate the email field (`email=email` passed to template) so the user doesn't have to retype it.

## 13. Definition of done
- [ ] Visiting `/login` with GET renders the login form
- [ ] Submitting the form with empty fields shows "All fields are required."
- [ ] Submitting with a valid email but wrong password shows "Invalid email or password."
- [ ] Submitting with an unregistered email shows "Invalid email or password."
- [ ] Submitting with correct credentials (e.g. `demo@spendly.com` / `demo123`) sets the session and redirects to `/`
- [ ] Visiting `/logout` clears the session and redirects to `/login`
- [ ] After logout, `session.get("user_id")` is `None`
