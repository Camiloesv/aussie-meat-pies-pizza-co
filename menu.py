"""Menu catalog for Aussie Meat Pies & Pizza Co. Prices in AUD."""

MENU = {
    "classic_meat_pie": {"name": "Classic Meat Pie", "price": 6.50},
    "chunky_steak_pie": {"name": "Chunky Steak Pie", "price": 7.50},
    "margherita_pizza": {"name": "Margherita Pizza", "price": 14.00},
    "pepperoni_pizza": {"name": "Pepperoni Pizza", "price": 16.00},
    "sausage_roll":    {"name": "Sausage Roll",    "price": 4.50},
}


def get_item(item_key):
    return MENU.get(item_key)


def get_price(item_key):
    item = MENU.get(item_key)
    if item is None:
        return 0.0
    return item["price"]
