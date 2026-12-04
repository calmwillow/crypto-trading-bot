import pandas as pd


def ma_signal(closes, fast=12, slow=26):
    s = pd.Series(closes)
    f = s.rolling(fast).mean()
    sl = s.rolling(slow).mean()
    if len(s) < slow + 1:
        return "hold"
    if f.iloc[-2] <= sl.iloc[-2] and f.iloc[-1] > sl.iloc[-1]:
        return "buy"
    if f.iloc[-2] >= sl.iloc[-2] and f.iloc[-1] < sl.iloc[-1]:
        return "sell"
    return "hold"
