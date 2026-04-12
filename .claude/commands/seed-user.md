---
description: Seed a new user into the Spendly SQLite database (random by default, or specify name/email/password)
allowed-tools: Bash
---

Insert a new user into the Spendly SQLite database (`spendly.db` in the project root).

Arguments: $ARGUMENTS

## Behaviour

**No arguments** (`/seed-user`):
- Generate a realistic Indian user automatically:
  - Name: random Indian first + last name (e.g. Rahul Sharma)
  - Email: derived from the name with a random 2–3 digit numeric suffix (e.g. rahul.sharma91@gmail.com)
  - Password: `"password123"` hashed with `werkzeug.security.generate_password_hash`
  - `created_at`: current datetime

**With arguments** (`/seed-user <name> <email> <password>`):
- Parse `$ARGUMENTS` as `<name> <email> <password>`.
- If any of the three values are missing, ask the user to supply them before proceeding.
- Use the provided values instead of generating random ones.

## Steps

1. Run a Python script using `Bash` that:
   a. Adds the project root to `sys.path` and imports `get_db` from `database.db`.
   b. Calls `get_db()` to open `spendly.db`.
   c. Checks whether a user with that email already exists:
      ```sql
      SELECT id, name FROM users WHERE email = ?
      ```
      If a row is found, stop immediately and report:
      > Failed: a user with the email `<email>` already exists (id=<id>, name=<name>). No new user was inserted.
   d. Hashes the password with `werkzeug.security.generate_password_hash`.
   e. Inserts the user:
      ```sql
      INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)
      ```
   f. Commits and closes the connection.
2. Print confirmation in this exact format (each field on its own line):
   ```
   ✔ User created successfully
   ─────────────────────────────
   ID       : <id>
   Name     : <name>
   Email    : <email>
   Password : <plain-text password>
   ─────────────────────────────
   ```

## Rules
- Use parameterized queries only — never string-format SQL.
- Store only the hashed password in the database — never the plain text.
- Print the plain-text password in the confirmation output so the user knows what to log in with.
- Use `get_db()` from `database/db.py` — do not call `sqlite3.connect()` directly.
