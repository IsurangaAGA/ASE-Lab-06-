import pytest
from src.product import Product
from src.catalog import Catalog
from src.cart import Cart

def setup_catalog():
    c = Catalog()
    c.add(Product("P1", "Phone", 100))
    return c

def test_add_item():
    cart = Cart(setup_catalog())
    cart.add_item("P1", 2)
    assert cart.items["P1"] == 2

def test_invalid_quantity():
    cart = Cart(setup_catalog())
    with pytest.raises(ValueError):
        cart.add_item("P1", 0)

def test_total():
    cart = Cart(setup_catalog())
    cart.add_item("P1", 2)
    assert cart.total() == 200

def test_remove_item():
    cart = Cart(setup_catalog())
    cart.add_item("P1", 2)
    cart.remove_item("P1")
    assert "P1" not in cart.items