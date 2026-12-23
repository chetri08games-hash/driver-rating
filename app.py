
import os
import psycopg
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "local-dev-key")

DATABASE_URL = os.environ.get("DATABASE_URL")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/submit", methods=["POST"])
def submit_review():
    rating = request.form.get("rating", type=int)
    review = request.form.get("review", "").strip()
    cookies = request.form.get("cookies", 0, type=int)

    if rating is None or not 1 <= rating <= 10:
        flash("Please select a valid rating.")
        return redirect(url_for("home"))

    if not review:
        flash("Please write a short review.")
        return redirect(url_for("home"))

    if rating < 8 or cookies not in [0, 1, 2, 3, 5]:
        cookies = 0

    if not DATABASE_URL:
        flash("Database connection is not configured.")
        return redirect(url_for("home"))

    try:
        with psycopg.connect(DATABASE_URL, sslmode="require") as connection:
            connection.execute(
                """
                INSERT INTO reviews (rating, review, cookies)
                VALUES (%s, %s, %s)
                """,
                (rating, review, cookies)
            )

        flash("Your review has been submitted. Thank you!")

    except Exception:
        app.logger.exception("Could not save review.")
        flash("Something went wrong. Please try again.")

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
