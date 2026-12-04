import boto3
import os

BUCKET_NAME = "cloud-file-storage-pranay-2026"
REGION = "eu-west-1"

s3 = boto3.client("s3", region_name=REGION)

def download_file(file_name):
    try:
        os.makedirs("downloads", exist_ok=True)

        download_path = os.path.join("downloads", file_name)

        s3.download_file(BUCKET_NAME, file_name, download_path)

        print(f"Successfully downloaded {file_name} from S3!")
        print(f"Saved location: {download_path}")

    except Exception as e:
        print("Download failed:", e)


if __name__ == "__main__":
    file_name = input("Enter S3 file name to download: ")
    download_file(file_name)

