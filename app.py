# app.py
from flask import Flask, render_template
from scraper import fetch_jobs_africa

app = Flask(__name__)

@app.route("/")
def home():
    jobs = fetch_jobs_africa(category="Development")
    return render_template("index.html", heading="🌍 Remote Tech Jobs (Africa)", jobs=jobs)

if __name__ == "__main__":
    app.run(debug=True)
