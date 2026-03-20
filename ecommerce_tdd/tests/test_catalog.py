from src.product import Product
from src.catalog import Catalog

def test_add_and_get_product():
    c = Catalog()
    p = Product("P1", "Phone", 100)
    c.add(p)
    assert c.get("P1") == p

def test_missing_product_returns_none():
    c = Catalog()
    assert c.get("X") is None