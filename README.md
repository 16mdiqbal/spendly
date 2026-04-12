# Spendly

A personal expense tracker built with Flask, targeting Indian Rupee (₹) users. Log expenses, spot spending patterns, and stay on budget — no spreadsheets needed.

## Tech Stack

- **Backend:** Flask 3.1.3, SQLite (raw SQL, no ORM), Werkzeug 3.1.6
- **Frontend:** Jinja2 server-side rendering, vanilla JS, custom CSS design system
- **Auth:** Flask sessions + Werkzeug password hashing
- **Testing:** pytest + pytest-flask

## Getting Started

```bash
# 1. Clone the repo
git clone <repo-url>
cd expense-tracker

# 2. Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
python app.py
```

App runs at **http://localhost:5001**

A demo account is seeded automatically on first run:
- **Email:** demo@spendly.com
- **Password:** demo123

## Running Tests

```bash
source venv/bin/activate && pytest
source venv/bin/activate && pytest -v                              # verbose
source venv/bin/activate && pytest tests/test_file.py::test_name  # single test
```

## Project Structure

```
expense-tracker/
├── app.py                  # Flask app, all routes
├── database/
│   └── db.py               # SQLite helpers (get_db, init_db, seed_db)
├── templates/
│   ├── base.html           # Master layout (navbar, footer)
│   ├── landing.html        # Marketing homepage
│   ├── login.html          # Login form
│   ├── register.html       # Registration form
│   ├── terms.html          # Terms and conditions
│   └── privacy.html        # Privacy policy
├── static/
│   ├── css/style.css       # Full design system (no CSS framework)
│   ├── js/main.js          # Client-side JS
│   └── favicon.svg         # Brand favicon
└── requirements.txt
```

## Roadmap

| Step | Feature | Status |
|------|---------|--------|
| 01 | Database setup | ✅ Done |
| 02 | Registration | ✅ Done |
| 03 | Login & logout | ✅ Done |
| 04 | Profile page | 🔲 Pending |
| 05 | Dashboard | 🔲 Pending |
| 06 | Expense filters | 🔲 Pending |
| 07 | Add expense | 🔲 Pending |
| 08 | Edit expense | 🔲 Pending |
| 09 | Delete expense | 🔲 Pending |

## Design System

All styling uses CSS variables — no CSS framework. Key tokens:

- **Colors:** `--ink` (dark), `--paper` (background), `--accent` (green `#1a472a`), `--accent-2` (orange), `--danger` (red)
- **Fonts:** DM Serif Display (headings), DM Sans (body)
- **Radii:** `--radius-sm` 6px · `--radius-md` 12px · `--radius-lg` 20px
