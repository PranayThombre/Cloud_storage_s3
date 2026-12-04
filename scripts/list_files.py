import boto3

BUCKET_NAME = "cloud-file-storage-pranay-2026"
REGION = "eu-west-1"

s3 = boto3.client("s3", region_name=REGION)

def list_files():
    try:
        response = s3.list_objects_v2(Bucket=BUCKET_NAME)

        files = response.get("Contents", [])

        if not files:
            print("No files found in S3 bucket.")
            return

        print("\nFiles available in S3 bucket:")

        for file in files:
            print(
                f"File: {file['Key']} | "
                f"Size: {file['Size']} bytes"
            )

    except Exception as e:
        print("Error listing files:", e)


if __name__ == "__main__":
    list_files()
