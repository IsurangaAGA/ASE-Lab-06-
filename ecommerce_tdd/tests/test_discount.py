from src.discount import apply_discounts

def test_bulk_discount():
    total = apply_discounts(1000, {"P1": 10}, {"P1": 100})
    assert total == 900  # 10% off

def test_order_discount():
    total = apply_discounts(1000, {"P1": 5}, {"P1": 200})
    assert total == 950  # 5% off