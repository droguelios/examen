import csv
import os

def save_dates_append(file_path, product):
    empty_file = not os.path.exists(file_path) or os.path.getsize(file_path) == 0
    with open(file_path, "a", newline="") as f:
        writer = csv.writer(f)
        if empty_file:
            writer.writerow(["name", "author", "category", "unit_price", "stock", "warranty"])
        writer.writerow([product["name"], product["author"], product["category"], product["unit_price"], product["stock"],])
        print("product save in of csv")

def save_dates(file_path, products):
    with open(file_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "author", "category", "unit_price", "stock"])
        for p in products:
            writer.writerow([p["name"], p["author"], p["category"], p["unit_price"], p["stock"]])
    print(f"products saves in {file_path}")

def download(inventory):
    product = []
    if not os.path.exists(inventory):
        return product
    with open(inventory, "r") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            name, author, category, unit_price, stock = row
            product.append({
                "name": name,
                "author": author,
                "category": category,
                "unit_price": float(unit_price),
                "stock": int(stock),
            })
    return product  
def add(products):
    # Validar name
    while True:
        name = input("name of the author: ").lower().strip()
        if any(char.isdigit() for char in name):
            print("the name is incorrect only words not numbers")
            continue
        break
    # Validar author
    while True:
        author = input("tillte of the product: ").lower().strip()
        if any(char.isdigit() for char in author):
            print("the author is incorrect only words not numbers")
            continue
        break
    # Validar category
    while True:
        category = input("category: ").lower().strip()
        if any(char.isdigit() for char in category):
            print("the category is incorrect only words not numbers")
            continue
        break
    # Validar números
    while True:
        try:
            unit_price = float(input("which is the price unit: "))
            stock = int(input("which is the stock: "))
            break  
        except ValueError:
            print("only numbers no words please")
            continue  
    print("it's saved ")
    print(f"{name}")
    print(f"{author}")
    print(f"{category}")
    print(f"{unit_price}")
    print(f"{stock}")
    
    confirm = input("do you want comfirm this products((Y) for continue or (N) not): ").upper()

    if confirm == "Y":

        products.append({
            "name": name,
            "author": author,
            "category": category,
            "unit_price": unit_price,
            "stock": stock,         
        })
        save_dates("products.csv", products)
        print("it's saved correct")
    else:
        print("nothin")

def view(product):
    if not product:
        print("there is nothing")
        return
    print("inventory current")
    for s in product:
        print(f"name: {s['name']}, author: {s['author']}, category: {s['category']}, price: {s['unit_price']}, stock: {s['stock']}")

def update(product):
    if not product:
        print("there is nothing")
        return
    update_dates = input("writting the product that you want update: ").lower().strip()
    found = False
    for p in product:
        if p["name"].lower() == update_dates:
            print("the product was found")
            new_price = input("enter the new price (enter for skip): ")
            new_stock = input("enter the new stock (enter for skip): ")
          
            if new_price:
                p["unit_price"] = float(new_price)
            if new_stock:
                p["stock"] = int(new_stock)
            save_dates("products.csv", product)
            found = True
            break
    if not found:
        print("there's nothing")

def delete(product):
    if not product:
        print("there is nothing")
        return
    name_for_delete = input("enter the name of the product: ").lower().strip()
    found = False
    for d in product:
        if d["name"].lower() == name_for_delete:
            print(f"the product {name_for_delete} was found")
            confirm = input("do you want delete this product? (Y/N): ").upper()
            if confirm == "Y":
                product.remove(d)
                save_dates("products.csv", product)
                print(f"the product {name_for_delete} was delete") 
                found = True
            else:
                print("nothing")
            break
    if not found:
        print("product not found")