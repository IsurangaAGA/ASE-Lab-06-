import pytest
from src.product import Product
from src.catalog import Catalog
from src.cart import Cart

class FakeInventory:
    def get_available(self, sku):
        return 5

def test_inventory_limit():
    c = Catalog()
    c.add(Product("P1", "Phone", 100))

    cart = Cart(c, FakeInventory())

    with pytest.raises(ValueError):
        cart.add_item("P1", 10)