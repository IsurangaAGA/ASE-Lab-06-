def apply_discounts(total, items, prices):
    # bulk discount
    for sku, qty in items.items():
        if qty >= 10:
            total *= 0.9

    # order discount
    if total >= 1000:
        total *= 0.95

    return total