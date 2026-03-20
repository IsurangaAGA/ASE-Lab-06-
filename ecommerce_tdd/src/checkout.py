class Checkout:
    def __init__(self, payment_gateway):
        self.payment = payment_gateway

    def process(self, amount, token):
        self.payment.charge(amount, token)
        return "Success"