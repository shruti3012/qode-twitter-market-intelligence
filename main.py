from analysis.tfidf_analysis import run_tfidf
from storage.parquet_writer import save_to_parquet
from utils.logger import logger
from scraper.driver import get_driver
from scraper.twitter_scraper import scrape_tweets
from storage.csv_writer import save_to_csv
from analysis.signal_generator import generate_signal
from visualization.plots import create_plots

logger.info("Application Started")

driver = get_driver()

driver.get("https://x.com/login")

input("Login to X and press Enter...")

driver.get("https://x.com/search?q=%23nifty50&src=typed_query&f=live")

tweets = scrape_tweets(driver)

save_to_csv(tweets)
save_to_parquet(tweets)

run_tfidf(tweets)

generate_signal(tweets)

create_plots()

print("\nFirst 5 Tweets\n")

for tweet in tweets[:5]:
    print("=" * 80)
    print(tweet)

input("\nPress Enter to Close...")

driver.quit()