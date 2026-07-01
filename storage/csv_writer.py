import pandas as pd
import os

def save_to_csv(tweets):

    os.makedirs("output", exist_ok=True)

    df = pd.DataFrame(tweets)

    df.to_csv(
        "output/tweets.csv",
        index=False,
        encoding="utf-8-sig"
    )

    print("Tweets saved successfully.")