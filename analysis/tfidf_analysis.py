import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer


def run_tfidf(tweets):

    texts = []

    for tweet in tweets:
        texts.append(tweet["tweet"])

    vectorizer = TfidfVectorizer(
        stop_words="english",
        max_features=100
    )

    tfidf_matrix = vectorizer.fit_transform(texts)

    feature_names = vectorizer.get_feature_names_out()

    scores = tfidf_matrix.sum(axis=0).A1

    df = pd.DataFrame({
        "word": feature_names,
        "score": scores
    })

    df = df.sort_values(
        by="score",
        ascending=False
    )

    df.to_csv(
        "output/tfidf_keywords.csv",
        index=False
    )

    print("\nTF-IDF Analysis Completed")