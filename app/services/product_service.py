from app.database import master_db

def list_products():

    products = []

    for product in master_db.products.find():

        products.append({
            "product_name": product["product_name"],
            "price": product["price"]
        })

    return products