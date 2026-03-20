class Cart:
    def __init__(self, catalog, inventory=None):
        self.catalog = catalog
        self.inventory = inventory
        self.items = {}

    def add_item(self, sku, qty):
        if qty <= 0:
            raise ValueError("Invalid quantity")

        product = self.catalog.get(sku)
        if not product:
            raise ValueError("Product not found")

        # inventory check (used later)
        if self.inventory:
            available = self.inventory.get_available(sku)
            if qty > available:
                raise ValueError("Not enough stock")

        self.items[sku] = self.items.get(sku, 0) + qty

    def remove_item(self, sku):
        if sku in self.items:
            del self.items[sku]

    def total(self):
        total = 0
        for sku, qty in self.items.items():
            product = self.catalog.get(sku)
            total += product.price * qty
        return total