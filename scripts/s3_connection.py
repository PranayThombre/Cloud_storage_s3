import boto3

# AWS configuration
BUCKET_NAME = "cloud-file-storage-pranay-2026"
REGION = "eu-west-1"

# Connect to AWS S3
s3 = boto3.client(
    "s3",
    region_name=REGION
)

# Test S3 connection
try:
    response = s3.list_objects_v2(
        Bucket=BUCKET_NAME
    )

    print("Successfully connected to AWS S3!")

    print("\nFiles available in bucket:")

    for obj in response.get("Contents", []):
        print(obj["Key"])

except Exception as e:
    print("Error connecting to S3:", e)
