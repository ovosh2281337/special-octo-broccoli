class DiscountStrategy:
    def apply(self, price):
        raise NotImplementedError


class NoDiscount(DiscountStrategy):
    def apply(self, price):
        return price


class PercentDiscount(DiscountStrategy):
    def __init__(self, percent):
        self.percent = percent

    def apply(self, price):
        return price * (1 - self.percent / 100)


class FixedDiscount(DiscountStrategy):
    def __init__(self, amount):
        self.amount = amount

    def apply(self, price):
        return max(0, price - self.amount)


class Order:
    def __init__(self, total, strategy):
        self.total = total
        self.strategy = strategy

    def setStrategy(self, strategy):
        self.strategy = strategy

    def getFinalPrice(self):
        return self.strategy.apply(self.total)
