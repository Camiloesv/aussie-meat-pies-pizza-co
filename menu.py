"""Menu catalog for Aussie Meat Pies & Pizza Co. Prices in AUD."""

MENU = {
    "classic_meat_pie": {"name": "Classic Meat Pie", "price": 6.50, "is_vegetarian": False},
    "chunky_steak_pie": {"name": "Chunky Steak Pie", "price": 7.50, "is_vegetarian": False},
    "margherita_pizza": {"name": "Margherita Pizza", "price": 14.00, "is_vegetarian": True},
    "pepperoni_pizza": {"name": "Pepperoni Pizza", "price": 16.00, "is_vegetarian": False},
    "sausage_roll":    {"name": "Sausage Roll",    "price": 4.50, "is_vegetarian": False},
}


def get_item(item_key):
    return MENU.get(item_key)


def get_price(item_key):
    item = MENU.get(item_key)
    if item is None:
        return 0.0
    return item["price"]


def get_vegetarian_items():
    return {k: v for k, v in MENU.items() if v.get("is_vegetarian")}
