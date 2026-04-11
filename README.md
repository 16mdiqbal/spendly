# Spendly

A personal expense tracker built with Flask, targeting Indian Rupee (₹) users. Log expenses, spot spending patterns, and stay on budget — no spreadsheets needed.

## Tech Stack

- **Backend:** Flask 3.1.3, SQLite (raw SQL, no ORM)
- **Frontend:** Jinja2 server-side rendering, vanilla JS, custom CSS design system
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

## Running Tests

```bash
source venv/bin/activate && pytest
source venv/bin/activate && pytest -v                          # verbose
source venv/bin/activate && pytest tests/test_file.py::test_name  # single test
```

## Project Structure

```
expense-tracker/
├── app.py              # Flask app, all routes
├── database/
│   └── db.py           # SQLite helpers (get_db, init_db, seed_db)
├── templates/
│   ├── base.html       # Master layout
│   ├── landing.html    # Marketing homepage
│   ├── login.html      # Login form
│   └── register.html   # Registration form
├── static/
│   ├── css/style.css   # Full design system (no CSS framework)
│   └── js/main.js      # Client-side JS
└── requirements.txt
```

## Features

- Log expenses by category, amount, date, and description
- Category breakdowns and monthly summaries
- Filter spending by custom date ranges
- User registration and login

## Current Status

This project is under active development.

**Completed:**
- Database layer (`get_db`, `init_db`, `seed_db`) with SQLite
- Demo user and sample expense data seeded on startup
- Landing page, login, and register pages

**Pending:**
- Authentication system (`/logout`, `/profile`)
- Expense management (`/expenses/add`, edit, delete)
- Dashboard with spending summaries
