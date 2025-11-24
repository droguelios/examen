import csv
import os
from datetime import datetime
# ==================== FUNCIONES DE CSV PARA VENTAS ====================
def load_sales(file_path):
    """Carga ventas desde CSV"""
    sales = []
    if not os.path.exists(file_path):
        return sales
    with open(file_path, "r") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            customer, customer_type, product, quantity, date, discount, total = row
            sales.append({
                "customer": customer,
                "customer_type": customer_type,
                "product": product,
                "quantity": int(quantity),
                "date": date,
                "discount": float(discount),
                "total": float(total)
            })
    return sales
def save_sales(file_path, sales):
    """Guarda ventas en CSV"""
    with open(file_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["customer", "customer_type", "product", "quantity", "date", "discount", "total"])
        for s in sales:
            writer.writerow([s["customer"], s["customer_type"], s["product"], 
                           s["quantity"], s["date"], s["discount"], s["total"]])
    print(f"sales saved in {file_path}")
# ==================== REGISTRAR VENTA ====================

def register_sale(products, sales):
    """Registra una nueva venta"""
    
    # 1. Pedir nombre del cliente

    customer = input("customer name: ").lower().strip()
    # 2. Pedir tipo de cliente

    print("\ncustomer types:")
    print("1. regular (0% discount)")
    print("2. vip (10% discount)")
    print("3. wholesale (15% discount)")

    while True:
        customer_type_option = input("select type (1-3): ").strip()
        if customer_type_option in ["1", "2", "3"]:
            break
        print("invalid option, choose 1, 2 or 3")
    types = {"1": "regular", "2": "vip", "3": "wholesale"}
    customer_type = types[customer_type_option]

    # 3. Mostrar productos disponibles

    if not products:
        print("no products available")
        return
    print("\navailable products:")

    for i, p in enumerate(products, 1):

        print(f"{i}. {p['name']} - author: {p['author']} - price: ${p['unit_price']} - stock: {p['stock']}")

    # 4. Pedir producto

    product_name = input("\nproduct name to buy: ").lower().strip()
    # 5. Buscar el producto

    product = None

    for p in products:
        if p["name"].lower() == product_name:
            product = p
            break
    if not product:
        print("product not found")
        return
    # 6. Pedir cantidad
    while True:
        try:
            quantity = int(input("quantity: "))
            if quantity <= 0:
                print("quantity must be greater than 0")
                continue
            break
        except ValueError:
            print("only numbers please")
    # 7. Validar stock

    if quantity > product["stock"]:
        print(f"insufficient stock! available: {product['stock']}")
        return
    
    # 8. Calcular descuento
    discounts = {"regular": 0, "vip": 10, "wholesale": 15}
    discount = discounts[customer_type]

    # 9. Calcular total

    subtotal = product["unit_price"] * quantity
    total = subtotal - (subtotal * discount / 100)

    # 10. Obtener fecha

    date = datetime.now().strftime("%Y-%m-%d")
    # 11. Mostrar resumen

    print("\n=== sale summary ===")
    print(f"customer: {customer}")
    print(f"type: {customer_type} (discount: {discount}%)")
    print(f"product: {product_name}")
    print(f"quantity: {quantity}")
    print(f"subtotal: ${subtotal:.2f}")
    print(f"discount: -${subtotal * discount / 100:.2f}")
    print(f"total: ${total:.2f}")

    # 12. Confirmar
    confirm = input("\nconfirm sale? (Y/N): ").upper()
    if confirm == "Y":
        # Actualizar stock
        product["stock"] -= quantity
        # Guardar productos actualizados
        from app import save_dates
        save_dates("products.csv", products)
        # Crear venta


        new_sale = {
            "customer": customer,
            "customer_type": customer_type,
            "product": product_name,
            "quantity": quantity,
            "date": date,
            "discount": discount,
            "total": total
        }
        # Agregar a la lista
        sales.append(new_sale)
        # Guardar ventas
        save_sales("sales.csv", sales)
        print("\nsale completed successfully!")
    else:
        print("sale cancelled")
# ==================== VER HISTORIAL DE VENTAS ====================
def view_sales(sales):
    """Muestra historial de ventas"""
    if not sales:
        print("no sales registered")
        return
    print("\n=== sales history ===")
    for i, s in enumerate(sales, 1):
        print(f"{i}. customer: {s['customer']} | type: {s['customer_type']} | "
              f"product: {s['product']} | quantity: {s['quantity']} | "
              f"date: {s['date']} | discount: {s['discount']}% | total: ${s['total']:.2f}")
# ==================== REPORTES ====================
def top_products(sales):
    """Top 3 productos más vendidos"""
    if not sales:
        print("no sales data")
        return
    # Contar ventas por producto
    product_sales = {}
    for s in sales:
        product_name = s["product"]
        if product_name in product_sales:
            product_sales[product_name] += s["quantity"]
        else:
            product_sales[product_name] = s["quantity"]
    # Ordenar de mayor a menor (usando lambda)
    sorted_products = sorted(product_sales.items(), key=lambda x: x[1], reverse=True)
    # Mostrar top 3
    print("\n=== top 3 products ===")
    for i, (product, quantity) in enumerate(sorted_products[:3], 1):
        print(f"{i}. {product}: {quantity} units sold")

def sales_by_author(sales, products):
    """Ventas agrupadas por marca"""
    if not sales:
        print("no sales data")
        return
    # Crear diccionario de productos para obtener marca
    product_author = {}
    for p in products:
        product_author[p["name"]] = p["author"]
    # Agrupar ventas por marca
    author_sales = {}
    for s in sales:
        product_name = s["product"]
        author = product_author.get(product_name, "unknown")
        if author in author_sales:
            author_sales[author] += s["total"]
        else:
            author_sales[author] = s["total"]
    # Mostrar resultados
    print("\n=== sales by author ===")
    for author, total in author_sales.items():
        print(f"{author}: ${total:.2f}")

def calculate_revenue(sales):
    """Calcula ingreso bruto y neto"""
    if not sales:
        print("no sales data")
        return
    # Calcular ingreso neto (con descuentos)
    net_revenue = sum(s["total"] for s in sales)
    # Calcular ingreso bruto (sin descuentos) usando lambda
    gross_revenue = sum(map(lambda s: s["total"] / (1 - s["discount"] / 100), sales))
    print("\n=== revenue report ===")
    print(f"gross revenue (without discounts): ${gross_revenue:.2f}")
    print(f"net revenue (with discounts): ${net_revenue:.2f}")
    print(f"total discounts applied: ${gross_revenue - net_revenue:.2f}")

def inventory(products, sales):
    """Reporte de rendimiento del inventario"""
    if not products:
        print("no products")
        return
    #Contar ventas por producto
    product_sales = {}
    for s in sales:
        product_name = s["product"]
        if product_name in product_sales:
            product_sales[product_name] += s["quantity"]
        else:
            product_sales[product_name] = s["quantity"]
    print("\n=== inventory performance ===")


    for p in products:


        sold = product_sales.get(p["name"], 0)


        print(f"{p['name']}: stock {p['stock']} | sold {sold} units")