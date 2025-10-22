"""
Project: Cloud ETL Concept (AWS Simulation)
Author: Joe Ngangu
Description:
Simulates a cloud-based ETL pipeline by extracting data from a public API,
transforming it with Pandas, and uploading it to AWS S3 using the Boto3 SDK.
"""

import pandas as pd
import requests
import boto3
from io import StringIO

def lambda_handler(event=None, context=None):
    # Extract data from public API
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {"vs_currency": "usd", "order": "market_cap_desc", "per_page": 20, "page": 1}
    data = requests.get(url, params=params).json()

    # Transform and select key fields
    df = pd.DataFrame(data)[["id", "symbol", "current_price", "market_cap", "total_volume"]]
    df.rename(columns={"id": "coin", "symbol": "ticker"}, inplace=True)

    # Simulate upload to AWS S3
    csv_buffer = StringIO()
    df.to_csv(csv_buffer, index=False)

    # Example AWS upload (commented out)
    # s3 = boto3.client("s3")
    # s3.put_object(Bucket="my-cloud-etl-bucket", Key="crypto_data.csv", Body=csv_buffer.getvalue())

    print("Simulated upload complete: crypto_data.csv would be sent to AWS S3")

if __name__ == "__main__":
    lambda_handler()
