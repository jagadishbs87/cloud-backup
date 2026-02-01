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

# Folder to restore into
RESTORE_DIR = "restored"
os.makedirs(RESTORE_DIR, exist_ok=True)

# List objects from S3
response = s3.list_objects_v2(Bucket=BUCKET)

if "Contents" not in response:
    print("No files found in S3.")
else:
    for obj in response["Contents"]:
        if not obj["Key"].endswith(".enc"):
            continue  # skip non-encrypted files

        enc_data = s3.get_object(Bucket=BUCKET, Key=obj["Key"])["Body"].read()
        dec_data = cipher.decrypt(enc_data)

        # Preserve directory structure when restoring
        filename = obj["Key"].replace(".enc", "")
        restore_path = os.path.join(RESTORE_DIR, filename)
        
        # Create directories if needed
        os.makedirs(os.path.dirname(restore_path), exist_ok=True)
        
        with open(restore_path, "wb") as f:
            f.write(dec_data)

        print("Restored:", filename)

print("Restore completed successfully!")
