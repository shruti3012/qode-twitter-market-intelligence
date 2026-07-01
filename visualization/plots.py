import os
import pandas as pd
import matplotlib.pyplot as plt


def create_plots():

    os.makedirs("output", exist_ok=True)

    df = pd.read_csv("output/trading_signals.csv")

    signal_counts = df["signal"].value_counts()

    plt.figure(figsize=(6, 5))

    signal_counts.plot(kind="bar")

    plt.title("Trading Signals")

    plt.xlabel("Signal")

    plt.ylabel("Count")

    plt.tight_layout()

    plt.savefig("output/trading_signals.png")

    plt.close()

    print("Trading Signal Chart Saved")