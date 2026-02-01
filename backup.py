import os
import boto3
from cryptography.fernet import Fernet

# Read AWS keys from environment variables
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

# Load encryption key
if not os.path.exists("key.key"):
    raise FileNotFoundError("key.key file not found. Please run generate_key.py first.")
with open("key.key", "rb") as key_file:
    key = key_file.read()
cipher = Fernet(key)

SOURCE_FOLDER = "data"

for root, _, files in os.walk(SOURCE_FOLDER):
    for file in files:
        path = os.path.join(root, file)
        
        # Preserve directory structure in S3
        relative_path = os.path.relpath(path, SOURCE_FOLDER)
        s3_key = relative_path.replace(os.sep, "/") + ".enc"

        with open(path, "rb") as f:
            data = f.read()

        encrypted = cipher.encrypt(data)

        s3.put_object(
            Bucket=BUCKET,
            Key=s3_key,
            Body=encrypted
        )

        print("Uploaded:", s3_key)

print("Backup completed successfully!")
