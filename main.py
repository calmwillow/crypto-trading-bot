import time

from bot.paper import PaperAccount
from bot.prices import get_candles
from bot.strategy import ma_signal

SYMBOL = "BTCUSDT"


def main():
    acc = PaperAccount()
    while True:
        candles = get_candles(SYMBOL)
        closes = [c[4] for c in candles]
        price = closes[-1]
        sig = ma_signal(closes)
        if sig == "buy":
            acc.buy(price)
        elif sig == "sell":
            acc.sell(price)
        print(f"{SYMBOL} {price:.2f} signal={sig} value={acc.value(price):.2f}")
        time.sleep(60 * 60)


if __name__ == "__main__":
    main()
