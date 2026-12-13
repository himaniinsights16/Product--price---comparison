# 🛍️ PriceWise – Smart Product Price Comparison

**Compare Prices. Save Money. Shop Smart.**

## 📌 Project Overview

PriceWise is a desktop-based product price comparison application developed using Python, Flask, HTML, CSS, and SQLite.

The application allows users to search for products and view available price records from two major online marketplaces: Amazon and Flipkart.

The main purpose of PriceWise is to make product price comparison easier by displaying marketplace information in one place.

## 🎯 Project Objectives

- Make product searching easier.
- Compare Amazon and Flipkart price records.
- Display product information in a user-friendly interface.
- Reduce the effort of checking multiple marketplaces separately.
- Build a desktop application using Python technologies.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Flask | Backend framework |
| HTML | Frontend structure |
| CSS | User interface design |
| SQLite | Database management |
| PyWebView | Desktop application window |
| SQL | Database queries |

## ✨ Main Features

1. **Product Search:** Search products using their names.
2. **Price Comparison:** View available Amazon and Flipkart prices together.
3. **Dashboard:** Access the application's main interface.
4. **Favourites:** Access the favourites section.
5. **Settings:** View application preferences.
6. **About Section:** View project information.
7. **Desktop Interface:** Run the application in a desktop window.

## 🏗️ Project Structure

```text
PriceWise/
│
├── app.py
├── desktop.py
├── init_db.py
├── pricewise.db
├── requirements.txt
├── PriceWise.spec
├── pricewise.ico
│
├── templates/
│   └── index.html
│
└── static/
    ├── css/
    │   └── style.css
    │
    └── images/
        └── pricewise-logo.png.jpeg
```

## ⚙️ How the Application Works

1. The user opens the PriceWise desktop application.
2. The user enters a product name in the search box.
3. Flask receives the search request.
4. The backend executes an SQL query.
5. SQLite returns matching product records.
6. The application displays the available marketplace prices.

## 🧩 Important Project Files

### 1. app.py – Backend

The backend is developed using Flask.

Main responsibilities:

- Creates the Flask application.
- Handles product search requests.
- Connects to the SQLite database.
- Executes SQL queries.
- Sends product results to the frontend.

Example:

```python
from flask import Flask, render_template, request
import sqlite3
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "pricewise.db")
```

### 2. desktop.py – Desktop Launcher

This file launches the Flask application inside a desktop window using PyWebView.

Main responsibilities:

- Starts the Flask server.
- Checks server availability.
- Displays the splash screen.
- Opens the PriceWise desktop window.

### 3. index.html – Frontend

The HTML file defines the structure of the application.

It contains:

- Navigation sections.
- Search form.
- Dashboard layout.
- Product comparison area.
- Application content sections.

Example:

```html
<link rel="stylesheet"
      href="{{ url_for('static',
      filename='css/style.css') }}">
```

### 4. style.css – User Interface Design

CSS controls the visual appearance of PriceWise.

It manages:

- Colours and backgrounds.
- Sidebar design.
- Product cards.
- Logo styling.
- Spacing and typography.
- Overall application layout.

Example:

```css
.sidebar-logo {
    width: 90px;
    height: 90px;
    object-fit: contain;
}
```

### 5. pricewise.db – Database

PriceWise uses SQLite to store product information and marketplace price records.

The main database tables are:

- `products`
- `marketplace_prices`

The product ID connects product details with their marketplace price records.

## 🗄️ Database Information

The prepared demonstration database contains:

- 519 product records.
- 1,038 marketplace price records.

These records are used to demonstrate product searching and price comparison.

**Important:** The current database contains sample/demo price records. The displayed prices are not verified live marketplace prices.

## ▶️ How to Run the Project

### Step 1: Install Python

Install Python on your computer.

### Step 2: Download the Repository

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 3: Open the Project Folder

```bash
cd PriceWise
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Initialize the Database

If setting up a fresh database:

```bash
python init_db.py
```

### Step 6: Run the Application

```bash
python desktop.py
```

The PriceWise desktop application should now open.

## 🚀 Future Scope

The project can be improved with:

- Integration of authorized marketplace APIs.
- Automatic price updates.
- Product price history.
- Price drop notifications.
- Improved product matching.
- Advanced search and filtering.
- AI-based product recommendations.

## ⚠️ Current Limitations

- The current database uses sample/demo price records.
- Live marketplace price verification is not yet implemented.
- Marketplace API integration is a planned improvement.
- Product availability and prices may differ on the actual marketplace websites.

## 🎓 Project Information

**Project Name:** PriceWise – Smart Product Price Comparison

**Developed By:** Himani Shukla

**Institute:** Sanskriti Institute of Computer

**Course:** Data Science

## 📌 Conclusion

PriceWise demonstrates how Python, Flask, SQLite, HTML, and CSS can be combined to develop a desktop-based product price comparison application.

The project provides a foundation for building a more advanced shopping comparison platform with live data integration and intelligent recommendations.

---

**Thank You!**

*PriceWise – Compare Prices, Shop Smart.*
