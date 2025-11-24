from app import save_dates, download, add, view, update, delete
from sale import load_sales, save_sales,register_sale,sales_by_author,inventory, view_sales,calculate_revenue,top_products

def menu():
    products = download("products.csv")
    sales = load_sales("sales.csv")
    if not products:
        products = [
            {"name": "rosalia", "author": "yasuo", "category": "mystery", "unit_price": 20000, "stock": 15,},
            {"name": "vendedor_de_rosas", "author": "pedro", "category": "horror", "unit_price": 50000, "stock": 30, },
            {"name": "respira", "author": "miguel", "category": "accion", "unit_price": 190000, "stock": 50, },
            {"name": "caves", "author": "rafael", "category": "world", "unit_price": 40000, "stock": 20, },
            {"name": "the thing", "author": "jhonny bravo", "category": "cartoons", "unit_price": 90000, "stock": 25, }
        ]
        save_dates("products.csv", products)
        print("5 products preloaded")

    while True:
        print("BOOKSTORE")
        print("1. Add product")
        print("2. View products")
        print("3. Update product")
        print("4. Delete product")
        print("5. Register sale")
        print("6. View sales history")
        print("7. Top 3 products")
        print("8. Sales by brand")
        print("9. Revenue report")
        print("10. Inventory performance")
        print("0. Exit")
        
        try:
            option = int(input("choose an option: "))
        except ValueError:
            print("choose a number please")
            continue
        # INVENTORY
        if option == 1:
            add(products)
        elif option == 2:
            view(products)
        elif option == 3:
            update(products)
        elif option == 4:
            delete(products)
        # SALES
        elif option == 5:
            register_sale(products, sales)
        elif option == 6:
            view_sales(sales)
        # REPORTS
        elif option == 7:
            top_products(sales)
        elif option == 8:
            sales_by_author(sales, products)
        elif option == 9:
            calculate_revenue(sales)
        elif option == 10:
            inventory(products,sales)
        # EXIT
        elif option == 0:
            print("goodbye!")
            break
        else:
            print("invalid option")
if __name__ == "__main__":


    menu()