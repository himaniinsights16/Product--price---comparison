from flask import Flask, render_template, request

app = Flask(__name__)
products = [
    {
    "name": "Laptop",
    "category": "Electronics",
    "amazon_price": 45000,
    "flipkart_price": 42999
},
    {"name": "Gaming Laptop", "category": "Electronics"},
    {"name": "HP Laptop", "category": "Electronics"},
    {"name": "Dell Laptop", "category": "Electronics"},
    {"name": "Wireless Headphones", "category": "Accessories"},
    {"name": "Bluetooth Headphones", "category": "Accessories"},
    {"name": "Keyboard", "category": "Accessories"},
    {"name": "Mechanical Keyboard", "category": "Accessories"},
    {"name": "Mouse", "category": "Accessories"},
    {"name": "Wireless Mouse", "category": "Accessories"},
    {"name": "Smart Watch", "category": "Wearables"},
    {"name": "Fitness Watch", "category": "Wearables"},
    {"name": "Mobile Phone", "category": "Mobiles"},
    {"name": "Samsung Phone", "category": "Mobiles"},
    {"name": "iPhone", "category": "Mobiles"},
    {"name": "Tablet", "category": "Electronics"},
    {"name": "Bluetooth Speaker", "category": "Accessories"},
    {"name": "Power Bank", "category": "Accessories"},
    {"name": "USB Cable", "category": "Accessories"},
    {"name": "Earbuds", "category": "Accessories"}
]
@app.route("/", methods=["GET", "POST"])
def home():
    search_query = ""
    results = []

    if request.method == "POST":
        search_query = request.form.get("product", "").strip()

        results = [
            product for product in products
            if search_query.lower() in product["name"].lower()
        ]

    for product in results:
        if "amazon_price" in product and "flipkart_price" in product:
            if product["amazon_price"] < product["flipkart_price"]:
                product["best_price"] = product["amazon_price"]
                product["best_platform"] = "Amazon"
            else:
                product["best_price"] = product["flipkart_price"]
                product["best_platform"] = "Flipkart"

    return render_template(
        "index.html",
        search_query=search_query,
        results=results
    )

if __name__ == "__main__":
    app.run(debug=True)
