# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Setup
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run the app (http://localhost:5001)
python app.py

# Run tests
pytest
pytest -v          # verbose
pytest path/to/test_file.py::test_name  # single test
```

## Architecture

**Spendly** is a Flask server-side rendered expense tracking app targeting Indian Rupee (₹) users.

- `app.py` — Flask app entry point; all routes defined here. Runs on port 5001.
- `database/db.py` — SQLite helpers: `get_db()`, `init_db()`, `seed_db()`. Currently stubs to be implemented.
- `templates/` — Jinja2 templates; `base.html` is the master layout with navbar/footer.
- `static/css/style.css` — Full design system (colors, typography, components). No CSS framework.
- `static/js/main.js` — Client-side JS stub.

**Stack:** Flask 3.1.3, SQLite (raw, no ORM), pytest + pytest-flask, vanilla JS.

**Design tokens** (defined in `style.css`): dark ink `#0f0f0f`, warm paper `#f7f6f3`, green accent `#1a472a`, orange accent `#c17f24`. Fonts: DM Serif Display (headings), DM Sans (body).

## Current State

Routes for `/logout`, `/profile`, `/expenses/add`, `/expenses/<id>/edit`, and `/expenses/<id>/delete` are placeholder stubs. The database layer (`database/db.py`) is not yet implemented. No authentication system exists yet.
