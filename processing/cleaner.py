import re

def clean_tweet(text):

    if not text:
        return ""

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text)

    # Remove URLs
    text = re.sub(r"http\S+", "", text)

    # Remove leading/trailing spaces
    text = text.strip()

    return text