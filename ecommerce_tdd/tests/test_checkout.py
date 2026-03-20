import pytest
from src.checkout import Checkout

class FakePayment:
    def __init__(self, should_fail=False):
        self.should_fail = should_fail

    def charge(self, amount, token):
        if self.should_fail:
            raise Exception("Payment failed")
        return True

def test_successful_payment():
    checkout = Checkout(FakePayment(False))
    result = checkout.process(100, "token")
    assert result == "Success"

def test_payment_failure():
    checkout = Checkout(FakePayment(True))
    with pytest.raises(Exception):
        checkout.process(100, "token")