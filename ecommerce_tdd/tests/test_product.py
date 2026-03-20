import pytest
from src.product import Product

def test_create_product_success():
    p = Product("P1", "Phone", 100)
    assert p.sku == "P1"
    assert p.name == "Phone"
    assert p.price == 100

def test_negative_price_should_fail():
    with pytest.raises(ValueError):
        Product("P2", "TV", -10)