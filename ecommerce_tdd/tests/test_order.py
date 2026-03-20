from src.order import Order, OrderRepository

class FakeRepo(OrderRepository):
    def __init__(self):
        self.saved = []

    def save(self, order):
        self.saved.append(order)

def test_order_saved():
    repo = FakeRepo()
    order = Order(["P1"], 100)
    repo.save(order)
    assert len(repo.saved) == 1