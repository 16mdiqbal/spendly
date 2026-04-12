# Spec: Registration

## 1. Overview
Registration allows a new user to create a Spendly account by submitting their name, email, password, and a confirm password field. On success the user is immediately logged in (session set) and redirected to the landing page. This is the entry point to the authenticated portion of the app and is a prerequisite for every subsequent step.

## 2. Depends on
- Step 01 — Database setup (`get_db`, `init_db`, `users` table)

## 3. Routes

- `GET /register` — render the registration form — public
- `POST /register` — validate fields, insert user, set session, redirect — public

## 4. Database changes

No new tables or columns. Uses the `users` table created in Step 01:

| Column        | Type    | Constraints                          |
|---------------|---------|--------------------------------------|
| id            | INTEGER | PRIMARY KEY AUTOINCREMENT            |
| name          | TEXT    | NOT NULL                             |
| email         | TEXT    | NOT NULL UNIQUE                      |
| password_hash | TEXT    | NOT NULL                             |
| created_at    | TEXT    | NOT NULL DEFAULT (datetime('now'))   |

## 5. Constants / enums

None.

## 6. Templates

- **Create:** `templates/register.html` — registration form with name, email, password, and confirm password fields; inline error display; link to login
- **Modify:** None

## 7. Files to change

- `app.py` — add POST handler logic to the existing `/register` route

## 8. Files to create

- `templates/register.html` — registration form template

## 9. New dependencies

No new dependencies.

## 10. Rules for implementation

- No SQLAlchemy or ORMs — raw `sqlite3` only
- Parameterised queries only — no string formatting in SQL
- Passwords hashed with `werkzeug.security` (`generate_password_hash` / `check_password_hash`)
- Use CSS variables — never hardcode hex values or font names
- All templates extend `base.html`
- Currency is always ₹ (Indian Rupee) — never use `$` or other symbols
- Use `flask.session` for auth state — set `session["user_id"] = cursor.lastrowid` on successful registration
- Do not redirect to a dashboard yet — redirect to `url_for("landing")` until Step 05 exists
- Re-render the form with sticky values (`name`, `email`) and an `error` message on validation failure — never lose user input

## 11. Expected behavior

**GET /register**
- Renders `register.html` with an empty form.

**POST /register — success path**
1. Strip whitespace from `name` and `email`.
2. Validate all four fields are non-empty.
3. Validate `len(password) >= 8`.
4. Validate `password == confirm_password`.
5. Query `users` for a row with matching `email`; if found, return duplicate-email error.
6. Insert `(name, email, generate_password_hash(password))` into `users`.
7. Set `session["user_id"] = cursor.lastrowid`.
8. Close the DB connection.
9. `redirect(url_for("landing"))`.

**POST /register — failure paths**
- Any field empty → re-render form with `error="All fields are required."`, sticky `name` and `email`.
- Password shorter than 8 chars → re-render with `error="Password must be at least 8 characters."`, sticky `name` and `email`.
- Passwords don't match → re-render with `error="Passwords do not match."`, sticky `name` and `email`.
- Email already in `users` → re-render with `error="This email is already registered."`, sticky `name` and `email`.
- Password fields are never echoed back to the form.

## 12. Error handling expectations

| Condition                        | User-facing message                       |
|----------------------------------|-------------------------------------------|
| Any field blank                  | "All fields are required."                |
| Password < 8 characters          | "Password must be at least 8 characters." |
| Passwords don't match            | "Passwords do not match."                 |
| Email already registered         | "This email is already registered."       |

Errors are shown inline above the form via the `{{ error }}` variable; the form retains `name` and `email` values but clears both password fields.

## 13. Definition of done

- [x] `GET /register` returns a 200 with the registration form
- [x] Submitting all valid fields creates a new row in `users` with a hashed password (not plain text)
- [x] After successful registration, `session["user_id"]` is set and the user is redirected to `/`
- [x] Submitting with any field blank re-renders the form with the correct error message
- [x] Submitting a password shorter than 8 characters re-renders with the correct error
- [x] Submitting mismatched passwords re-renders with `"Passwords do not match."`
- [x] Submitting a duplicate email re-renders with the correct error
- [x] Name and email fields retain their values after a failed submission
- [x] Password fields are never pre-populated after a failed submission
- [x] Passwords are stored as a Werkzeug hash, never as plain text
- [x] The "Sign in" link on the form navigates to `/login`
