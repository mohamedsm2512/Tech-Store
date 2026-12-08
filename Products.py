import csv

products = []
with open("products.csv", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        row["id"] = int(row["id"])
        row["price"] = int(row["price"])
        products.append(row)


def find_product(product_id):
    for item in products:
        if item["id"] == product_id:
            return item
    return None


def search_products(text):
    text = text.strip().lower()

    if text == "":
        return products
    if text.isdigit():
        return [p for p in products if p["id"] == int(text)]
    return [p for p in products if text in p["name"].lower()]


def sort_products(items, choice):
    if choice == "Low to High":
        return sorted(items, key=lambda p: p["price"])
    if choice == "High to Low":
        return sorted(items, key=lambda p: p["price"], reverse=True)
    return items
