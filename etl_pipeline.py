import logging
import time
from datetime import datetime, timezone
from extract import extract_crypto_data
from transform import transform_crypto_data
from load import load_crypto_data

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

INTERVAL_SECONDS = 5 * 60  # 5 minutes

def run_etl():
    logger.info("ETL Pipeline started...")
    try:
        logger.info("Extracting data...")
        raw_data = extract_crypto_data()

        logger.info("Transforming data...")
        records = transform_crypto_data(raw_data)

        logger.info("Loading data...")
        load_crypto_data(records)

        logger.info(f"ETL completed successfully at {datetime.now(timezone.utc)}")

    except Exception as e:
        logger.error(f"ETL Pipeline failed: {e}")

if __name__ == "__main__":
    logger.info(f"ETL Worker started. Running every {INTERVAL_SECONDS // 60} minutes...")

    while True:
        run_etl()
        logger.info(f"Sleeping for {INTERVAL_SECONDS // 60} minutes...")
        time.sleep(INTERVAL_SECONDS)
