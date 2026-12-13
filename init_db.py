
import sqlite3

# Connect to SQLite database
connection = sqlite3.connect("pricewise.db")

# Read SQL file
with open("pricewise_100_products_demo.sql", "r", encoding="utf-8") as file:
    sql_script = file.read()

# Execute SQL commands
connection.executescript(sql_script)

connection.commit()
connection.close()

print("PriceWise database created successfully!")
print("100 products and their marketplace records are ready.")
