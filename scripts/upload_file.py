import boto3
import os

BUCKET_NAME = "cloud-file-storage-pranay-2026"
REGION = "eu-west-1"

s3 = boto3.client("s3", region_name=REGION)

def upload_file(file_path):
    try:
        if not os.path.isfile(file_path):
            print("Error: File does not exist!")
            return

        file_name = os.path.basename(file_path)

        s3.upload_file(file_path, BUCKET_NAME, file_name)

        print(f"Successfully uploaded {file_name} to S3!")

    except Exception as e:
        print("Upload failed:", e)


if __name__ == "__main__":
    path = input("Enter file path to upload: ")
    upload_file(path)

