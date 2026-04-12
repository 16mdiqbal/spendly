from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash
from database.db import get_db, init_db, seed_db

app = Flask(__name__)
app.secret_key = "spendly-dev-secret-key"


@app.template_filter("format_date")
def format_date(value: str) -> str:
    return datetime.strptime(value[:10], "%Y-%m-%d").strftime("%B %-d, %Y")


@app.context_processor
def inject_current_user():
    user = None
    if session.get("user_id"):
        db = get_db()
        user = db.execute("SELECT id, name FROM users WHERE id = ?", (session["user_id"],)).fetchone()
        db.close()
    return {"current_user": user}


# ------------------------------------------------------------------ #
# Routes                                                              #
# ------------------------------------------------------------------ #

@app.route("/")
def landing():
    return render_template("landing.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if session.get("user_id"):
        return redirect(url_for("landing"))
    if request.method == "GET":
        return render_template("register.html")

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    password = request.form.get("password", "")
    confirm_password = request.form.get("confirm_password", "")

    if not name or not email or not password or not confirm_password:
        return render_template("register.html", error="All fields are required.", name=name, email=email)

    if len(password) < 8:
        return render_template("register.html", error="Password must be at least 8 characters.", name=name, email=email)

    if password != confirm_password:
        return render_template("register.html", error="Passwords do not match.", name=name, email=email)

    db = get_db()
    existing = db.execute("SELECT id FROM users WHERE email = ?", (email,)).fetchone()
    if existing:
        db.close()
        return render_template("register.html", error="This email is already registered.", name=name, email=email)

    cursor = db.execute(
        "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
        (name, email, generate_password_hash(password)),
    )
    db.commit()
    session["user_id"] = cursor.lastrowid
    db.close()

    return redirect(url_for("landing"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if session.get("user_id"):
        return redirect(url_for("landing"))
    if request.method == "GET":
        return render_template("login.html")

    email = request.form.get("email", "").strip()
    password = request.form.get("password", "")

    if not email or not password:
        return render_template("login.html", error="All fields are required.", email=email)

    db = get_db()
    row = db.execute("SELECT id, password_hash FROM users WHERE email = ?", (email,)).fetchone()

    if row is None or not check_password_hash(row["password_hash"], password):
        db.close()
        return render_template("login.html", error="Invalid email or password.", email=email)

    session["user_id"] = row["id"]
    db.close()

    return redirect(url_for("landing"))


# ------------------------------------------------------------------ #
# Placeholder routes — students will implement these                  #
# ------------------------------------------------------------------ #

@app.route("/terms")
def terms():
    return render_template("terms.html")


@app.route("/privacy")
def privacy():
    return render_template("privacy.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/profile", methods=["GET", "POST"])
def profile():
    if not session.get("user_id"):
        return redirect(url_for("login"))

    if request.method == "GET":
        db = get_db()
        user = db.execute(
            "SELECT id, name, email, created_at FROM users WHERE id = ?",
            (session["user_id"],)
        ).fetchone()
        db.close()
        return render_template("profile.html", user=user)

    form = request.form.get("form")

    # --- Account details (name + email) ---
    if form == "account":
        name_input  = request.form.get("name", "").strip()
        email_input = request.form.get("email", "").strip()

        db = get_db()
        user = db.execute(
            "SELECT id, name, email, created_at FROM users WHERE id = ?",
            (session["user_id"],)
        ).fetchone()

        changes_made = False

        if name_input and name_input != user["name"]:
            db.execute("UPDATE users SET name = ? WHERE id = ?",
                       (name_input, session["user_id"]))
            changes_made = True

        if email_input and email_input != user["email"]:
            conflict = db.execute(
                "SELECT id FROM users WHERE email = ? AND id != ?",
                (email_input, session["user_id"])
            ).fetchone()
            if conflict:
                db.close()
                return render_template("profile.html", user=user,
                                       account_error="That email is already in use.",
                                       name=name_input, email=email_input)
            db.execute("UPDATE users SET email = ? WHERE id = ?",
                       (email_input, session["user_id"]))
            changes_made = True

        if changes_made:
            db.commit()
            user = db.execute(
                "SELECT id, name, email, created_at FROM users WHERE id = ?",
                (session["user_id"],)
            ).fetchone()
            db.close()
            return render_template("profile.html", user=user,
                                   account_success="Account details updated.")

        db.close()
        return render_template("profile.html", user=user,
                               account_success="No changes made.")

    # --- Password change ---
    if form == "password":
        current_pw = request.form.get("current_password", "")
        new_pw     = request.form.get("new_password", "")
        confirm_pw = request.form.get("confirm_password", "")

        db = get_db()
        user = db.execute(
            "SELECT id, name, email, password_hash, created_at FROM users WHERE id = ?",
            (session["user_id"],)
        ).fetchone()

        if not new_pw:
            db.close()
            return render_template("profile.html", user=user,
                                   password_error="Enter a new password.")
        if not current_pw:
            db.close()
            return render_template("profile.html", user=user,
                                   password_error="Enter your current password to set a new one.")
        if not check_password_hash(user["password_hash"], current_pw):
            db.close()
            return render_template("profile.html", user=user,
                                   password_error="Current password is incorrect.")
        if len(new_pw) < 8:
            db.close()
            return render_template("profile.html", user=user,
                                   password_error="New password must be at least 8 characters.")
        if new_pw != confirm_pw:
            db.close()
            return render_template("profile.html", user=user,
                                   password_error="New passwords do not match.")

        db.execute("UPDATE users SET password_hash = ? WHERE id = ?",
                   (generate_password_hash(new_pw), session["user_id"]))
        db.commit()
        user = db.execute(
            "SELECT id, name, email, created_at FROM users WHERE id = ?",
            (session["user_id"],)
        ).fetchone()
        db.close()
        return render_template("profile.html", user=user,
                               password_success="Password updated successfully.")

    return redirect(url_for("profile"))


@app.route("/profile/delete", methods=["POST"])
def delete_account():
    if not session.get("user_id"):
        return redirect(url_for("login"))

    password = request.form.get("password", "")
    db = get_db()
    user = db.execute(
        "SELECT id, name, email, password_hash, created_at FROM users WHERE id = ?",
        (session["user_id"],)
    ).fetchone()

    if not password or not check_password_hash(user["password_hash"], password):
        db.close()
        return render_template("profile.html", user=user,
                               delete_error="Incorrect password. Account not deleted.")

    db.execute("DELETE FROM expenses WHERE user_id = ?", (session["user_id"],))
    db.execute("DELETE FROM users WHERE id = ?", (session["user_id"],))
    db.commit()
    db.close()
    session.clear()
    return redirect(url_for("landing"))


@app.route("/expenses/add")
def add_expense():
    return "Add expense — coming in Step 7"


@app.route("/expenses/<int:id>/edit")
def edit_expense(id):
    return "Edit expense — coming in Step 8"


@app.route("/expenses/<int:id>/delete")
def delete_expense(id):
    return "Delete expense — coming in Step 9"


if __name__ == "__main__":
    with app.app_context():
        init_db()
        seed_db()
    app.run(debug=True, port=5001)
