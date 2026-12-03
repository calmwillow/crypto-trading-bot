class PaperAccount:
    def __init__(self, usdt=1000.0):
        self.usdt = usdt
        self.coin = 0.0
        self.trades = []

    def buy(self, price, fee=0.001):
        if self.usdt <= 0:
            return
        self.coin = self.usdt / price * (1 - fee)
        self.trades.append(("buy", price, self.usdt))
        self.usdt = 0.0

    def sell(self, price, fee=0.001):
        if self.coin <= 0:
            return
        self.usdt = self.coin * price * (1 - fee)
        self.trades.append(("sell", price, self.usdt))
        self.coin = 0.0

    def value(self, price):
        return self.usdt + self.coin * price
