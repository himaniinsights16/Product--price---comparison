import sqlite3
import os
import zlib
from urllib.parse import quote_plus
from datetime import date

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pricewise.db")

# 20 categories x 20 product types = 400 additional demo products.
CATALOG = {
    "Mobiles": {
        "brands": ["Samsung", "Redmi", "Realme", "Motorola", "OnePlus"],
        "items": ["5G Smartphone 128GB", "5G Smartphone 256GB", "Pro Smartphone 128GB", "Pro Smartphone 256GB",
                  "Smartphone 8GB RAM", "Smartphone 12GB RAM", "Budget Smartphone 64GB", "Budget Smartphone 128GB",
                  "Plus Smartphone 128GB", "Plus Smartphone 256GB", "Ultra Smartphone 256GB", "Ultra Smartphone 512GB",
                  "Camera Smartphone 128GB", "Camera Smartphone 256GB", "AMOLED Smartphone 128GB",
                  "AMOLED Smartphone 256GB", "Gaming Smartphone 256GB", "Gaming Smartphone 512GB",
                  "Foldable Smartphone 256GB", "Compact Smartphone 128GB"],
        "range": (7000, 110000)
    },
    "Laptops": {
        "brands": ["HP", "Dell", "Lenovo", "ASUS", "Acer"],
        "items": ["Core i3 Laptop 8GB RAM", "Core i5 Laptop 16GB RAM", "Core i7 Laptop 16GB RAM",
                  "Ryzen 3 Laptop 8GB RAM", "Ryzen 5 Laptop 16GB RAM", "Ryzen 7 Laptop 16GB RAM",
                  "Slim Laptop 8GB RAM", "Slim Laptop 16GB RAM", "Business Laptop 16GB RAM",
                  "Student Laptop 8GB RAM", "Gaming Laptop RTX 3050", "Gaming Laptop RTX 4050",
                  "Gaming Laptop RTX 4060", "2-in-1 Touch Laptop", "OLED Laptop 16GB RAM",
                  "Creator Laptop 16GB RAM", "Chromebook 8GB RAM", "Laptop 512GB SSD",
                  "Laptop 1TB SSD", "Portable Laptop 14-inch"],
        "range": (28000, 180000)
    },
    "Audio": {
        "brands": ["boAt", "JBL", "Sony", "Noise", "Realme"],
        "items": ["Wireless Headphones", "Bluetooth Earbuds", "Noise Cancelling Headphones",
                  "Neckband Earphones", "Wired Gaming Headset", "Over-Ear Headphones",
                  "True Wireless Earbuds", "Bluetooth Speaker", "Portable Party Speaker",
                  "Soundbar 2.1 Channel", "Soundbar 5.1 Channel", "Studio Monitor Headphones",
                  "USB-C Earphones", "Sports Bluetooth Earphones", "Kids Wireless Headphones",
                  "Conference Speakerphone", "Mini Bluetooth Speaker", "Premium Wireless Earbuds",
                  "Gaming Earbuds", "Wireless Microphone"],
        "range": (500, 25000)
    },
    "Wearables": {
        "brands": ["Noise", "boAt", "Fire-Boltt", "Amazfit", "Fastrack"],
        "items": ["Fitness Smartwatch", "AMOLED Smartwatch", "Bluetooth Calling Watch",
                  "GPS Smartwatch", "Round Dial Smartwatch", "Square Dial Smartwatch",
                  "Fitness Band", "Kids Smartwatch", "Rugged Smartwatch", "Premium Smartwatch",
                  "Sports Smartwatch", "Health Tracking Watch", "Metal Strap Smartwatch",
                  "Silicone Strap Smartwatch", "Women Smartwatch", "Men Smartwatch",
                  "Smart Ring", "Smart Band with GPS", "1.9-inch Smartwatch", "2.0-inch Smartwatch"],
        "range": (900, 18000)
    },
    "Tablets": {
        "brands": ["Samsung", "Lenovo", "Xiaomi", "Apple", " realme".strip()],
        "items": ["Wi-Fi Tablet 64GB", "Wi-Fi Tablet 128GB", "5G Tablet 128GB",
                  "5G Tablet 256GB", "Android Tablet 4GB RAM", "Android Tablet 8GB RAM",
                  "Tablet with Keyboard", "Student Tablet 128GB", "Drawing Tablet",
                  "Compact Tablet 8-inch", "Tablet 10-inch", "Tablet 11-inch",
                  "Tablet 12-inch", "AMOLED Tablet", "Gaming Tablet", "Kids Learning Tablet",
                  "Premium Tablet 128GB", "Premium Tablet 256GB", "Tablet 6GB RAM", "Tablet 12GB RAM"],
        "range": (6000, 95000)
    },
    "Cameras": {
        "brands": ["Canon", "Nikon", "Sony", "Fujifilm", "Panasonic"],
        "items": ["Mirrorless Camera Body", "DSLR Camera Kit", "4K Vlogging Camera",
                  "Compact Digital Camera", "Action Camera 4K", "Action Camera 5K",
                  "Instant Print Camera", "Full Frame Mirrorless Camera", "APS-C Camera",
                  "Camera with 18-55mm Lens", "Camera with 50mm Lens", "Travel Zoom Camera",
                  "Webcam Full HD", "Webcam 4K", "360 Degree Action Camera",
                  "Camera Tripod Kit", "Wireless Camera Flash", "Camera Lens 50mm",
                  "Camera Lens 24-70mm", "Camera Lens 70-300mm"],
        "range": (1500, 250000)
    },
    "Monitors": {
        "brands": ["Acer", "LG", "Samsung", "BenQ", "ASUS"],
        "items": ["22-inch Full HD Monitor", "24-inch Full HD Monitor", "27-inch Full HD Monitor",
                  "27-inch QHD Monitor", "32-inch 4K Monitor", "34-inch Ultrawide Monitor",
                  "24-inch IPS Monitor", "27-inch IPS Monitor", "Gaming Monitor 144Hz",
                  "Gaming Monitor 165Hz", "Gaming Monitor 240Hz", "Curved Monitor 27-inch",
                  "Curved Monitor 32-inch", "Portable Monitor 15-inch", "4K UHD Monitor",
                  "USB-C Monitor", "Office Monitor 22-inch", "Designer Monitor 27-inch",
                  "HDR Monitor 32-inch", "Touchscreen Monitor 24-inch"],
        "range": (6500, 85000)
    },
    "Keyboards": {
        "brands": ["Logitech", "Dell", "HP", "Redragon", "Cosmic Byte"],
        "items": ["Wireless Keyboard", "Mechanical Keyboard", "RGB Gaming Keyboard",
                  "Compact Mechanical Keyboard", "Bluetooth Keyboard", "Wired USB Keyboard",
                  "Ergonomic Keyboard", "Membrane Keyboard", "Tenkeyless Keyboard",
                  "Full Size Gaming Keyboard", "Multimedia Keyboard", "Silent Keyboard",
                  "Rechargeable Keyboard", "Mini Keyboard", "Mac Compatible Keyboard",
                  "Office Keyboard", "Low Profile Keyboard", "Hot Swappable Keyboard",
                  "White Backlit Keyboard", "Wireless Keyboard Mouse Combo"],
        "range": (400, 12000)
    },
    "Mice": {
        "brands": ["Logitech", "HP", "Dell", "Razer", "Lenovo"],
        "items": ["Wireless Optical Mouse", "Bluetooth Mouse", "Wired USB Mouse",
                  "RGB Gaming Mouse", "Ergonomic Wireless Mouse", "Silent Click Mouse",
                  "Rechargeable Mouse", "Vertical Ergonomic Mouse", "Precision Gaming Mouse",
                  "Lightweight Gaming Mouse", "Multi-Device Mouse", "Travel Mini Mouse",
                  "Office Mouse", "Ambidextrous Mouse", "Programmable Gaming Mouse",
                  "High DPI Mouse", "Wireless Gaming Mouse", "USB-C Mouse",
                  "Trackball Mouse", "Silent Wireless Mouse"],
        "range": (250, 15000)
    },
    "Printers": {
        "brands": ["HP", "Canon", "Epson", "Brother", "Pantum"],
        "items": ["Ink Tank Printer", "All-in-One Inkjet Printer", "Laser Printer",
                  "Monochrome Laser Printer", "Colour Laser Printer", "Wi-Fi Inkjet Printer",
                  "Duplex Laser Printer", "Photo Printer", "Compact Home Printer",
                  "Office Multifunction Printer", "Wireless All-in-One Printer",
                  "A3 Ink Tank Printer", "Document Scanner Printer", "Portable Photo Printer",
                  "Single Function Laser Printer", "Automatic Duplex Printer",
                  "High Volume Printer", "USB Inkjet Printer", "Business Laser Printer",
                  "Smart Tank Printer"],
        "range": (3500, 65000)
    },
    "Kitchen": {
        "brands": ["Philips", "Prestige", "Bajaj", "Havells", "Pigeon"],
        "items": ["Mixer Grinder 750W", "Electric Kettle 1.5L", "Air Fryer 4L",
                  "Pop-up Toaster", "Induction Cooktop", "Rice Cooker 1.8L",
                  "OTG  OTG 20L".replace("OTG  ", ""), "Solo Microwave 20L",
                  "Food Processor", "Hand Blender", "Sandwich Maker",
                  "Electric Chopper", "Coffee Maker", "Juicer Mixer",
                  "Wet Grinder", "Digital Kitchen Scale", "Water Purifier",
                  "Electric Pressure Cooker", "Multi-Cooker", "Dishwasher Compact"],
        "range": (700, 35000)
    },
    "Home Appliances": {
        "brands": ["LG", "Samsung", "Whirlpool", "IFB", "Voltas"],
        "items": ["Single Door Refrigerator 190L", "Double Door Refrigerator 253L",
                  "Front Load Washing Machine 6.5kg", "Top Load Washing Machine 7kg",
                  "Split AC 1 Ton 3 Star", "Split AC 1.5 Ton 5 Star", "Window AC 1.5 Ton",
                  "Desert Air Cooler", "Room Air Purifier", "Cordless Vacuum Cleaner",
                  "Robot Vacuum Cleaner", "Wet and Dry Vacuum Cleaner", "Clothes Dryer",
                  "Mini Refrigerator 45L", "Chest Freezer 200L", "Ceiling Fan 1200mm",
                  "Tower Fan", "Room Heater", "Dehumidifier", "Water Dispenser"],
        "range": (2500, 110000)
    },
    "Televisions": {
        "brands": ["Samsung", "LG", "Sony", "TCL", "Xiaomi"],
        "items": ["32-inch HD Smart TV", "40-inch Full HD Smart TV", "43-inch 4K Smart TV",
                  "50-inch 4K Smart TV", "55-inch 4K Smart TV", "65-inch 4K Smart TV",
                  "75-inch 4K Smart TV", "32-inch Android TV", "43-inch QLED TV",
                  "50-inch QLED TV", "55-inch OLED TV", "65-inch OLED TV",
                  "4K Google TV 43-inch", "4K Google TV 55-inch", "Full HD LED TV 40-inch",
                  "Ultra HD LED TV 50-inch", "Mini LED TV 55-inch", "Gaming TV 65-inch",
                  "Smart TV 32-inch", "Smart TV 便携".replace("便携", "Portable")],
        "range": (9000, 250000)
    },
    "Furniture": {
        "brands": ["Wakefit", "Nilkamal", "Godrej", "IKEA", "Sleepyhead"],
        "items": ["Study Table", "Computer Desk", "Office Chair", "Ergonomic Chair",
                  "Gaming Chair", "Bookshelf 5 Shelf", "Metal Storage Rack",
                  "Shoe Rack 4 Tier", "Queen Bed Frame", "Single Bed Frame",
                  "Wardrobe 2 Door", "Wardrobe 3 Door", "TV Entertainment Unit",
                  "Coffee Table", "Side Table", "Dining Table 4 Seater",
                  "Recliner Chair", "Foldable Study Table", "Kitchen Storage Cabinet",
                  "Mattress Queen Size"],
        "range": (1200, 65000)
    },
    "Fashion": {
        "brands": ["Puma", "Adidas", "Nike", "Roadster", "U.S. Polo Assn."],
        "items": ["Men Casual Sneakers", "Women Running Shoes", "Unisex Sports Shoes",
                  "Men Casual Shirt", "Women Kurti", "Men Jeans", "Women Jeans",
                  "Unisex Hoodie", "Men Track Pants", "Women Leggings",
                  "Cotton T-Shirt", "Formal Trousers", "Women Handbag",
                  "Men Wallet", "Women Sandals", "Men Formal Shoes",
                  "Sports Jacket", "Ethnic Wear Set", "Casual Backpack", "Winter Sweater"],
        "range": (350, 12000)
    },
    "Footwear": {
        "brands": ["Puma", "Adidas", "Nike", "Sparx", "Campus"],
        "items": ["Men Running Shoes", "Women Running Shoes", "Walking Shoes",
                  "Training Shoes", "Basketball Shoes", "Football Shoes",
                  "Casual Sneakers", "Canvas Shoes", "Formal Shoes",
                  "Loafers", "Flip Flops", "Slides", "Women Flats",
                  "Women Heels", "Hiking Shoes", "Trekking Shoes",
                  "Cricket Shoes", "Badminton Shoes", "School Shoes", "Clogs"],
        "range": (400, 14000)
    },
    "Bags": {
        "brands": ["Skybags", "American Tourister", "Safari", "Wildcraft", "Puma"],
        "items": ["Laptop Backpack 15.6-inch", "College Backpack", "Travel Backpack 40L",
                  "Office Laptop Bag", "Cabin Trolley Bag", "Medium Trolley Bag",
                  "Large Trolley Bag", "Duffel Gym Bag", "Women Shoulder Bag",
                  "Women Tote Bag", "Sling Bag", "Messenger Bag",
                  "School Backpack", "Hiking Backpack 50L", "Camera Backpack",
                  "Anti Theft Backpack", "Leather Laptop Bag", "Weekender Bag",
                  "Kids School Bag", "旅行 Duffel Bag".replace("旅行", "Travel")],
        "range": (500, 18000)
    },
    "Watches": {
        "brands": ["Casio", "Titan", "Fastrack", "Timex", "Sonata"],
        "items": ["Analog Watch for Men", "Analog Watch for Women", "Digital Sports Watch",
                  "Chronograph Watch", "Stainless Steel Watch", "Leather Strap Watch",
                  "Silicone Strap Watch", "Minimal Dial Watch", "Classic Dress Watch",
                  "Water Resistant Watch", "Outdoor Digital Watch", "Couple Watch Set",
                  "Automatic Mechanical Watch", "Multifunction Watch", "Rose Gold Watch",
                  "Black Dial Watch", "Silver Dial Watch", "Kids Analog Watch",
                  "Unisex Casual Watch", "Premium Analog Watch"],
        "range": (500, 30000)
    },
    "Books & Stationery": {
        "brands": ["Classmate", "Parker", "Camlin", "Cello", "Reynolds"],
        "items": ["A4 Notebook Pack", "Hardcover Notebook", "Spiral Notebook Pack",
                  "Ball Pen Pack", "Gel Pen Pack", "Fountain Pen",
                  "Geometry Box", "Art Colour Pencil Set", "Watercolour Set",
                  "Sketchbook A4", "Office File Folder Pack", "Sticky Notes Pack",
                  "Whiteboard Marker Set", "Desk Organizer", "Scientific Calculator",
                  "Exam Pad", "Planner Diary", "Highlighter Set",
                  "Drawing Sheet Pack", "Pencil Set"],
        "range": (80, 3500)
    },
    "Sports & Fitness": {
        "brands": ["Decathlon", "Cosco", "Nivia", "Yonex", "Boldfit"],
        "items": ["Yoga Mat 6mm", "Adjustable Dumbbell Set", "Resistance Band Set",
                  "Skipping Rope", "Cricket Bat", "Football Size 5",
                  "Basketball Size 7", "Badminton Racket", "Tennis Racket",
                  "Table Tennis Bat Set", "Gym Gloves", "Ab Roller",
                  "Exercise Cycle", "Treadmill", "Foam Roller",
                  "Knee Support Pair", "Sports Water Bottle", "Camping Tent 2 Person",
                  "Hiking Trekking Pole", "Pull Up Bar"],
        "range": (150, 55000)
    },
    "Accessories": {
        "brands": ["Anker", "Portronics", "Ambrane", "Stuffcool", "Zebronics"],
        "items": ["Power Bank 10000mAh", "Power Bank 20000mAh", "USB-C Fast Charger",
                  "65W Laptop Charger", "USB-C Cable 1m", "Braided Charging Cable",
                  "Wireless Charging Pad", "USB Hub 4 Port", "Type-C Hub 7-in-1",
                  "Laptop Cooling Pad", "Laptop Stand", "Phone Tripod",
                  "Mobile Holder", "Car Phone Mount", "Bluetooth Adapter",
                  "USB Flash Drive 64GB", "External SSD 1TB", "External HDD 2TB",
                  "MicroSD Card 128GB", "Surge Protector Power Strip"],
        "range": (200, 18000)
    }
}

def make_price(name, platform, low, high):
    seed = zlib.crc32((name + platform).encode("utf-8"))
    value = low + (seed % (high - low + 1))
    # Round to a sensible demo price increment.
    return max(99, int(round(value / 10) * 10))

def main():
    connection = sqlite3.connect(DB_PATH)
    connection.execute("PRAGMA foreign_keys = ON")
    connection.executescript("""
    CREATE TABLE IF NOT EXISTS products (
        product_id INTEGER PRIMARY KEY AUTOINCREMENT,
        product_name TEXT NOT NULL,
        category TEXT NOT NULL,
        normalized_name TEXT NOT NULL UNIQUE
    );
    CREATE TABLE IF NOT EXISTS marketplace_prices (
        record_id INTEGER PRIMARY KEY AUTOINCREMENT,
        product_id INTEGER NOT NULL,
        platform TEXT NOT NULL CHECK(platform IN ('Amazon','Flipkart')),
        price_inr INTEGER NOT NULL CHECK(price_inr > 0),
        product_url TEXT NOT NULL,
        price_checked_on TEXT NOT NULL,
        data_type TEXT NOT NULL DEFAULT 'DEMO' CHECK(data_type IN ('DEMO','VERIFIED')),
        FOREIGN KEY(product_id) REFERENCES products(product_id),
        UNIQUE(product_id, platform)
    );
    CREATE INDEX IF NOT EXISTS idx_products_name ON products(normalized_name);
    CREATE INDEX IF NOT EXISTS idx_prices_product ON marketplace_prices(product_id);
    """)

    added = 0
    today = date.today().isoformat()
    for category, details in CATALOG.items():
        brands = details["brands"]
        low, high = details["range"]
        for i, item in enumerate(details["items"]):
            brand = brands[i % len(brands)]
            name = f"{brand} {item}"
            normalized = " ".join(name.lower().split())
            cursor = connection.execute(
                "INSERT OR IGNORE INTO products(product_name, category, normalized_name) VALUES (?, ?, ?)",
                (name, category, normalized)
            )
            if cursor.rowcount == 1:
                added += 1
            product_id_row = connection.execute(
                "SELECT product_id FROM products WHERE normalized_name = ?", (normalized,)
            ).fetchone()
            product_id = product_id_row[0]
            amazon = make_price(name, "Amazon", low, high)
            flipkart = make_price(name, "Flipkart", low, high)
            for platform, price, url in [
                ("Amazon", amazon, "https://www.amazon.in/s?k=" + quote_plus(name)),
                ("Flipkart", flipkart, "https://www.flipkart.com/search?q=" + quote_plus(name))
            ]:
                connection.execute(
                    """INSERT OR IGNORE INTO marketplace_prices
                    (product_id, platform, price_inr, product_url, price_checked_on, data_type)
                    VALUES (?, ?, ?, ?, ?, 'DEMO')""",
                    (product_id, platform, price, url, today)
                )

    connection.commit()
    total_products = connection.execute("SELECT COUNT(*) FROM products").fetchone()[0]
    total_prices = connection.execute("SELECT COUNT(*) FROM marketplace_prices").fetchone()[0]
    connection.close()

    print(f"New products added: {added}")
    print(f"Total products in database: {total_products}")
    print(f"Total marketplace price records: {total_prices}")
    print("All prices generated by this script are illustrative DEMO values, not live prices.")

if __name__ == "__main__":
    main()
