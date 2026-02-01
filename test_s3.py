import os
import boto3

# Read from environment variables
AWS_KEY = os.getenv("AWS_ACCESS_KEY_ID")
AWS_SECRET = os.getenv("AWS_SECRET_ACCESS_KEY")
REGION = "ap-south-1"
BUCKET = "cloud-backup-jaggu"

if not AWS_KEY or not AWS_SECRET:
    raise RuntimeError("AWS credentials not found in environment variables. Please set AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY.")

# Create S3 client
s3 = boto3.client(
    "s3",
    aws_access_key_id=AWS_KEY,
    aws_secret_access_key=AWS_SECRET,
    region_name=REGION
)

# File to upload (must exist in same folder)
FILE_NAME = "test.txt"

if not os.path.exists(FILE_NAME):
    raise FileNotFoundError(f"File {FILE_NAME} not found.")

# Upload
s3.upload_file(FILE_NAME, BUCKET, FILE_NAME)
print("Uploaded to S3 successfully!")
