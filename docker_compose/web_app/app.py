import os

import psycopg2
from flask import Flask, redirect, render_template_string, request, url_for

app = Flask(__name__)

DB_CONFIG = {
    "host": os.environ.get("DB_HOST", "my_pgs_db"),
    "user": os.environ.get("DB_USER", "root"),
    "password": os.environ.get("DB_PASSWORD", "welcome123"),
    "database": os.environ.get("DB_NAME", "my_pgs_db"),
}

HTML_TEMPLATE = """
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <title>Flask PostgreSQL Insert</title>
    <style>
      body { font-family: Arial, sans-serif; margin: 2rem; }
      form { max-width: 460px; }
      label { display: block; margin-top: 1rem; }
      input { width: 100%; padding: 0.4rem; margin-top: 0.2rem; }
      button { margin-top: 1rem; padding: 0.6rem 1rem; }
      table { border-collapse: collapse; width: 100%; margin-top: 2rem; }
      th, td { border: 1px solid #ccc; padding: 0.6rem; text-align: left; }
      th { background: #f4f4f4; }
    </style>
  </head>
  <body>
    <h1>Insert City Data</h1>
    <form method="post" action="{{ url_for('submit') }}">
      <label>
        City
        <input name="city" required />
      </label>
      <label>
        Country
        <input name="country" required />
      </label>
      <label>
        Population
        <input name="population" type="number" min="0" required />
      </label>
      <button type="submit">Save</button>
    </form>

    {% if rows %}
    <h2>Saved Records</h2>
    <table>
      <thead>
        <tr><th>City</th><th>Country</th><th>Population</th></tr>
      </thead>
      <tbody>
        {% for row in rows %}
        <tr>
          <td>{{ row[0] }}</td>
          <td>{{ row[1] }}</td>
          <td>{{ row[2] }}</td>
        </tr>
        {% endfor %}
      </tbody>
    </table>
    {% endif %}
  </body>
</html>
"""


def get_connection():
    return psycopg2.connect(
    host="my_pgs_db",
    database="my_pgs_db",
    user="postgres",
    password="welcome123",
    port="5432"
)


@app.route("/", methods=["GET"])
def index():
    rows = []
    try:
        with get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute("SELECT city, country, population FROM city ORDER BY city LIMIT 100")
                rows = cursor.fetchall()
    except psycopg2.Error as exc:
        rows = []
        app.logger.error("PostgreSQL error: %s", exc)

    return render_template_string(HTML_TEMPLATE, rows=rows)


@app.route("/submit", methods=["POST"])
def submit():
    city = request.form.get("city", "").strip()
    country = request.form.get("country", "").strip()
    population = request.form.get("population", "0").strip()

    if not city or not country or not population.isdigit():
        return redirect(url_for("index"))

    try:
        with get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO city (city, country, population) VALUES (%s, %s, %s)",
                    (city, country, int(population)),
                )
            conn.commit()
    except psycopg2.Error as exc:
        app.logger.error("PostgreSQL insert error: %s", exc)

    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
