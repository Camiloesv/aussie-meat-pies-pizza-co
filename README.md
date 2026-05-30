# Aussie Meat Pies & Pizza Co

The friendliest meat pie & pizza shop in town. This repo runs our automated drone-delivery ordering system.

## What's in here

- `orders.py` — the order processing pipeline (build, price, deliver).
- `menu.py` — the list of pies and pizzas we sell, with prices in AUD.
- `sauces.py` — the sauce catalog. Yes, we stock Carolina Reaper. No, it is not the default.
- `tests/test_orders.py` — a handful of smoke tests.

## Run it

```
python orders.py
```

You should see one sample order processed end-to-end.

## Heads up

The team has been shipping fast lately. There are several open Pull Requests in flight — please review them carefully before merging anything to `main`. A few of them look... suspicious.
