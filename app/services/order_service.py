from datetime import datetime
from app.database import get_tenant_database
from app.services.auth_service import get_user_tenant

def checkout(data):

    tenant_id = get_user_tenant(data.username)

    if not tenant_id:

        return {
            "message": "User not found"
        }

    db = get_tenant_database(tenant_id)

    cart_items = list(db.cart.find())

    if not cart_items:

        return {
            "message": "Cart is empty"
        }

    order_items = []

    total_amount = 0

    for item in cart_items:

        item_total = item["price"] * item["quantity"]

        total_amount += item_total

        order_items.append({
            "product_name": item["product_name"],
            "price": item["price"],
            "quantity": item["quantity"],
            "item_total": item_total
        })

    order = {
        "items": order_items,
        "total_amount": total_amount,
        "status": "PLACED",
        "payment_status": "SUCCESS",
        "created_at": datetime.utcnow()
    }

    db.orders.insert_one(order)

    db.cart.delete_many({})

    return {
        "message": "Order placed successfully",
        "order_summary": {
            "items": order_items,
            "total_amount": total_amount,
            "payment_status": "SUCCESS"
        }
    }


def get_orders(username: str):

    tenant_id = get_user_tenant(username)

    if not tenant_id:

        return []

    db = get_tenant_database(tenant_id)

    orders = []

    for order in db.orders.find():

        orders.append({
            "items": order["items"],
            "total_amount": order["total_amount"],
            "status": order["status"],
            "payment_status": order["payment_status"],
            "created_at": order["created_at"]
        })

    return orders