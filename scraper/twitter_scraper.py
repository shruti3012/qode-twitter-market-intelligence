from selenium.webdriver.common.by import By
from processing.cleaner import clean_tweet
import time


def scrape_tweets(driver):

    tweets = []
    unique_tweets = set()

    scroll_count = 0

    while len(unique_tweets) < 300:

        articles = driver.find_elements(By.XPATH, "//article")

        print(f"Visible Tweets: {len(articles)}")

        for article in articles:

            text = article.text.strip()

            if not text:
                continue

            if text in unique_tweets:
                continue

            unique_tweets.add(text)

            lines = text.split("\n")

            if len(lines) > 2:
             timestamp = lines[2]
            
            username = ""
            timestamp = ""
            tweet_text = clean_tweet(text)
            hashtags = []
            mentions = []
            

            if len(lines) > 0:
                username = lines[0]

            if len(lines) > 3:
                tweet_text = clean_tweet("\n".join(lines[3:]))

            for word in text.split():
                if word.startswith("#"):
                    hashtags.append(word)

                if word.startswith("@"):
                    mentions.append(word)

            tweets.append({
                "username": username,
                "timestamp": timestamp,
                "tweet": tweet_text,
                "hashtags": ",".join(hashtags),
                "mentions": ",".join(mentions)
            })

        print(f"Collected: {len(tweets)}")

        driver.execute_script(
            "window.scrollTo(0, document.body.scrollHeight);"
        )

        time.sleep(3)

        scroll_count += 1

        if scroll_count >= 50:
            break

    return tweets