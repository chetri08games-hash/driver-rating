
from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from pathlib import Path

# Create our Flask application
app = Flask(__name__)

app.secret_key = "driver-rating-development-key"

# Database location
DATABASE = Path(__file__).with_name("reviews.db")


# Connect to our database
def get_database():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


# Create the reviews table
def create_database():

    connection = get_database()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS reviews (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            rating INTEGER NOT NULL,
            review TEXT NOT NULL,
            cookies INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


# Homepage
@app.route("/")
def home():

    return render_template("index.html")


# Receive submitted reviews
@app.route("/submit", methods=["POST"])
def submit_review():

    rating = request.form.get("rating", type=int)
    review = request.form.get("review", "").strip()
    cookies = request.form.get("cookies", 0, type=int)

    # Check rating
    if rating is None or not 1 <= rating <= 10:
        flash("Please select a valid rating.")
        return redirect(url_for("home"))

    # Check review
    if not review:
        flash("Please write a short review.")
        return redirect(url_for("home"))

    # Cookie bonus is available only for ratings of 8+
    if rating < 8:
        cookies = 0

    if cookies not in [0, 1, 2, 3, 5]:
        cookies = 0

    # Save review to database
    connection = get_database()

    connection.execute(
        """
        INSERT INTO reviews (rating, review, cookies)
        VALUES (?, ?, ?)
        """,
        (rating, review, cookies)
    )

    connection.commit()
    connection.close()

    flash("Your review has been submitted. Thank you!")

    return redirect(url_for("home"))


# Start the application
if __name__ == "__main__":

    create_database()

    app.run(debug=True)
