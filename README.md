# Cloud ETL Concept (AWS Simulation)

## Overview
This project simulates how a cloud-based ETL pipeline would run using AWS services.
It extracts market data from a public API, transforms it using Pandas, and demonstrates how the data could be uploaded to AWS S3.
The code structure mirrors a real AWS Lambda function that automates data processing and storage in the cloud.

## Steps
1. Extract market data from a public API.
2. Transform and clean the dataset.
3. Simulate uploading the processed file to AWS S3 using the boto3 SDK.
4. Print a success message to represent a completed upload.

## Tools Used
- Python
- Pandas
- Requests
- Boto3
- AWS (Simulated)

## Output
- A CSV file (crypto_data.csv) that would be uploaded to AWS S3 in a live setup.

## Key Skills Demonstrated
- Understanding of AWS data flow (Lambda → S3 → Database)
- Python automation for data processing
- Cloud ETL architecture simulation

## Notes
This is a conceptual project built to demonstrate awareness of cloud-based data pipelines.
It’s part of my data engineering portfolio to show how traditional ETL scripts translate into cloud-hosted workflows.
