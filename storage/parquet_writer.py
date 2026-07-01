import os
import pandas as pd


def save_to_parquet(data):

    os.makedirs("output", exist_ok=True)

    df = pd.DataFrame(data)

    df.to_parquet(
        "output/tweets.parquet",
        index=False
    )

    print("Parquet File Saved Successfully")