from app.database import get_tenant_database, master_db
from app.services.auth_service import get_user_tenant

def add_to_cart(data):

    tenant_id = get_user_tenant(data.username)

    if not tenant_id:

        return {
            "message": "User not found"
        }

    db = get_tenant_database(tenant_id)

    added_products = []

    for item in data.items:

        product = master_db.products.find_one({
            "product_name": item.product_name
        })

        if not product:

            continue

        cart_item = {
            "product_name": product["product_name"],
            "price": product["price"],
            "quantity": item.quantity
        }

        db.cart.insert_one(cart_item)

        added_products.append({
            "product_name": product["product_name"],
            "quantity": item.quantity
        })

    return {
        "message": "Products added to cart",
        "products": added_products
    }