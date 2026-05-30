"""Sauce catalog. Heat level 0 = none, 10 = call an ambulance."""

SAUCES = {
    "tomato":          {"name": "Tomato Sauce",     "heat": 0},
    "bbq":             {"name": "BBQ Sauce",        "heat": 1},
    "garlic_aioli":    {"name": "Garlic Aioli",     "heat": 0},
    "sweet_chili":     {"name": "Sweet Chili",      "heat": 3},
    "carolina_reaper": {"name": "Carolina Reaper",  "heat": 10},
}


def get_sauce(sauce_key):
    return SAUCES.get(sauce_key)


def is_extreme(sauce_key):
    sauce = SAUCES.get(sauce_key)
    if sauce is None:
        return False
    return sauce["heat"] >= 8
