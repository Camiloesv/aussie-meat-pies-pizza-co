"""Order processing pipeline for Aussie Meat Pies & Pizza Co."""

from menu import get_price
from sauces import get_sauce


GST_RATE = 0.10


def build_order(customer_name, item_key, quantity=1, sauce_key=None):
    """Build an order dict. Default quantity is one. No sauce unless asked."""
    return {
        "customer_name": customer_name,
        "item_key": item_key,
        "quantity": quantity,
        "sauce_key": sauce_key,
        "status": "pending",
    }


def calculate_total(order):
    """Total = unit price times quantity."""
    price = get_price(order["item_key"])
    quantity = order["quantity"]
    total = price * quantity
    return total


def calculate_gst(subtotal):
    """Australian GST is 10% on the subtotal."""
    return subtotal * GST_RATE


def apply_discount(order, total):
    """Give a 5% discount on orders over $10."""
    if total > 10:
        total = total * 0.95
    return total


def process_order(order):
    """Mark the order as delivered after it has been built and priced."""
    subtotal = calculate_total(order)
    subtotal = apply_discount(order, subtotal)
    gst = calculate_gst(subtotal)
    order["gst"] = gst
    order["total"] = subtotal + gst
    order["status"] = "delivered"
    return order


def describe_order(order):
    sauce = get_sauce(order["sauce_key"])
    sauce_name = sauce["name"] if sauce else "no sauce"
    return (
        f"Order for {order['customer_name']}: "
        f"{order['quantity']} x {order['item_key']} with {sauce_name}. "
        f"Total: ${order['total']:.2f}. Status: {order['status']}."
    )


if __name__ == "__main__":
    sample = build_order("Bruce", "classic_meat_pie", quantity=2, sauce_key="tomato")
    process_order(sample)
    print(describe_order(sample))
