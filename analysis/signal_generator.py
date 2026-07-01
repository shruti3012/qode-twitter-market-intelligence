import pandas as pd


POSITIVE_WORDS = [
    "buy",
    "bullish",
    "breakout",
    "profit",
    "gain",
    "green",
    "up",
    "long",
    "positive",
    "support"
]

NEGATIVE_WORDS = [
    "sell",
    "bearish",
    "loss",
    "red",
    "down",
    "crash",
    "fall",
    "short",
    "negative",
    "resistance"
]


def generate_signal(tweets):

    results = []

    for tweet in tweets:

        text = tweet["tweet"].lower()

        positive = 0
        negative = 0

        for word in POSITIVE_WORDS:
            if word in text:
                positive += 1

        for word in NEGATIVE_WORDS:
            if word in text:
                negative += 1

        score = positive - negative

        if score > 0:
            signal = "BUY"

        elif score < 0:
            signal = "SELL"

        else:
            signal = "HOLD"

        results.append({
            "username": tweet["username"],
            "signal": signal,
            "score": score
        })

    df = pd.DataFrame(results)

    df.to_csv(
        "output/trading_signals.csv",
        index=False
    )

    print("Trading Signals Generated")