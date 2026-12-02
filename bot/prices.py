import requests

BINANCE = "https://api.binance.com/api/v3/klines"


def get_candles(symbol="BTCUSDT", interval="1h", limit=200):
    r = requests.get(BINANCE, params={"symbol": symbol, "interval": interval, "limit": limit}, timeout=10)
    r.raise_for_status()
    # open time, open, high, low, close, volume
    return [(c[0], float(c[1]), float(c[2]), float(c[3]), float(c[4]), float(c[5])) for c in r.json()]
