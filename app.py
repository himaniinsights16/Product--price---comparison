
from flask import Flask, render_template, request
import sqlite3
import os
from urllib.parse import quote_plus

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "pricewise.db")


def search_products(query):
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    sql = """
        SELECT
            p.product_id,
            p.product_name,
            p.category,

            MAX(CASE
                WHEN m.platform = 'Amazon'
                THEN m.price_inr
            END) AS amazon_price,

            MAX(CASE
                WHEN m.platform = 'Flipkart'
                THEN m.price_inr
            END) AS flipkart_price,

            MAX(CASE
                WHEN m.platform = 'Amazon'
                THEN m.product_url
            END) AS amazon_url,

            MAX(CASE
                WHEN m.platform = 'Flipkart'
                THEN m.product_url
            END) AS flipkart_url,

            MAX(m.data_type) AS data_type,
            MAX(m.price_checked_on) AS price_checked_on

        FROM products p

        JOIN marketplace_prices m
        ON p.product_id = m.product_id

        WHERE p.normalized_name LIKE ?

        GROUP BY
            p.product_id,
            p.product_name,
            p.category

        ORDER BY p.product_name
    """

    results = connection.execute(
        sql, (f"%{query.strip().lower()}%",)
    ).fetchall()

    connection.close()
    return results


@app.route("/", methods=["GET", "POST"])
def home():

    search_query = ""
    products = []

    if request.method == "POST":
        search_query = request.form.get(
            "product", ""
        ).strip()

        if search_query:
            products = search_products(search_query)

    comparison_ready = any(
        p["amazon_price"] is not None
        and p["flipkart_price"] is not None
        for p in products
    )

    return render_template(
        "index.html",
        search_query=search_query,
        products=products,
        comparison_ready=comparison_ready,
        amazon_search_url=(
            "https://www.amazon.in/s?k="
            + quote_plus(search_query)
        ),
        flipkart_search_url=(
            "https://www.flipkart.com/search?q="
            + quote_plus(search_query)
        )
    )


if __name__ == "__main__":
    app.run(debug=False)
