# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**Spendly** is a personal expense tracking web app for Indian Rupee (₹) users. It lets users register an account, log daily expenses by category, and view spending summaries and patterns over time.

**Target users:** Individuals in India tracking personal finances.

**Core features (planned):**
- User registration and login
- Add, edit, and delete expenses with category, amount, date, and description
- Dashboard with monthly spending summary and category breakdowns
- Filter expenses by date range

## Commands

```bash
# Setup
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run the app (http://localhost:5001)
source venv/bin/activate && python app.py

# Run tests
source venv/bin/activate && pytest
source venv/bin/activate && pytest -v
source venv/bin/activate && pytest tests/test_file.py::test_name
```

## Architecture

All HTML is rendered server-side by Jinja2 — no frontend build step, no JS framework. The request lifecycle is: browser → Flask route in `app.py` → query via `database/db.py` → render Jinja2 template → HTML response.

```text
expense-tracker/
├── app.py                  # All routes
├── database/
│   └── db.py               # SQLite helpers (get_db, init_db, seed_db)
├── templates/
│   ├── base.html           # Master layout
│   ├── landing.html        # Marketing homepage
│   ├── login.html          # Login form
│   ├── register.html       # Registration form
│   ├── terms.html          # Terms and conditions
│   └── privacy.html        # Privacy policy
├── static/
│   ├── css/style.css       # Full design system
│   └── js/main.js          # Client-side JS
└── requirements.txt
```

**Stack:** Flask 3.1.3, SQLite (raw SQL, no ORM), Werkzeug 3.1.6, pytest + pytest-flask.

**Data flow:**
1. Route function in `app.py` calls `get_db()` to obtain a SQLite connection
2. Executes raw SQL and fetches results as `sqlite3.Row` objects
3. Passes data to `render_template()` — templates access it as context variables

## Design System

All tokens are CSS variables defined in `style.css` — always use these, never hardcode values:

- **Colors:** `--ink` `#0f0f0f`, `--paper` `#f7f6f3`, `--accent` `#1a472a` (green), `--accent-2` `#c17f24` (orange), `--danger` `#c0392b`
- **Fonts:** `--font-display` DM Serif Display (headings), `--font-body` DM Sans (body)
- **Radii:** `--radius-sm` 6px, `--radius-md` 12px, `--radius-lg` 20px

## Code Style

- **Python:** snake_case for variables and functions; use type hints on all new functions
- **SQL:** raw SQL strings via `sqlite3` — no ORM, no query builders
- **Routes:** one route per function in `app.py`; use `flask.request.method` to handle GET/POST in the same function
- **Templates:** extend `base.html` always; keep logic out of templates — pass data from the route
- **CSS:** use CSS variables from `style.css` for all colors, fonts, and radii — never hardcode values

- **Functions:** keep small and focused — single responsibility per function

## Critical Rules

- Never use an ORM — all database access must use raw `sqlite3` SQL strings
- Never introduce a CSS framework (Bootstrap, Tailwind, etc.) — the custom design system in `style.css` is the only styling layer
- Always use `werkzeug.security` (`generate_password_hash` / `check_password_hash`) for passwords — never store plain text
- All routes must go in `app.py` — do not create separate blueprint files unless explicitly asked
- Currency is always Indian Rupee (₹) — never use `$` or other symbols anywhere in templates or code

## Roadmap

- [x] Step 01 — Database setup (`database/db.py`: `get_db`, `init_db`, `seed_db`)
- [x] Step 02 — Registration (form, DB insert, session set on success)
- [x] Step 03 — Login & logout (login POST handler, session management, logout clears session)
- [ ] Step 04 — Profile page (view and edit account details)
- [ ] Step 05 — Dashboard (monthly spending summary, category breakdown)
- [ ] Step 06 — Expense filters (filter expense list by date range)
- [ ] Step 07 — Add expense (form, DB insert)
- [ ] Step 08 — Edit expense (form, DB update)
- [ ] Step 09 — Delete expense (confirmation, DB delete)

Mark steps complete by changing `- [ ]` to `- [x]` after implementation.

## Implementation Status

Stub routes (return plain strings):

- `GET /logout` — Step 03
- `GET /profile` — Step 04
- `GET/POST /expenses/add` — Step 07
- `GET/POST /expenses/<id>/edit` — Step 08
- `POST /expenses/<id>/delete` — Step 09

`GET /login` renders the template but has no POST handler — implement in Step 03.
