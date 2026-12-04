
import boto3
import os
import logging
from botocore.exceptions import ClientError, BotoCoreError

# ==========================================
# 1. LOGGING CONFIGURATION
# ==========================================

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


# ==========================================
# 2. AWS CONFIGURATION
# ==========================================

BUCKET_NAME = "cloud-file-storage-pranay-2026"
REGION = "eu-west-1"

# Connect to S3 using EC2 IAM Role
s3 = boto3.client("s3", region_name=REGION)


# ==========================================
# 3. UPLOAD FILE
# ==========================================

def upload_file():

    file_path = input("Enter local file path: ").strip()

    if not os.path.isfile(file_path):
        print("Error: File does not exist!")
        logger.warning("Upload failed: File not found - %s", file_path)
        return

    file_name = os.path.basename(file_path)

    try:
        s3.upload_file(file_path, BUCKET_NAME, file_name)

        print(f"Successfully uploaded {file_name}!")
        logger.info("File uploaded successfully: %s", file_name)

    except (ClientError, BotoCoreError, OSError):
        print("Upload failed. Check the application log.")
        logger.exception("Upload failed: %s", file_name)


# ==========================================
# 4. DOWNLOAD FILE
# ==========================================

def download_file():

    file_name = input("Enter S3 file name: ").strip()

    if not file_name:
        print("File name cannot be empty!")
        logger.warning("Download failed: Empty file name")
        return

    os.makedirs("downloads", exist_ok=True)

    destination = os.path.join(
        "downloads", os.path.basename(file_name)
    )

    try:
        s3.download_file(BUCKET_NAME, file_name, destination)

        print(f"Successfully downloaded to {destination}!")
        logger.info("File downloaded successfully: %s", file_name)

    except (ClientError, BotoCoreError, OSError):
        print("Download failed. Check the application log.")
        logger.exception("Download failed: %s", file_name)


# ==========================================
# 5. LIST FILES
# ==========================================

def list_files():

    try:
        response = s3.list_objects_v2(Bucket=BUCKET_NAME)

        print("\n========== S3 BUCKET FILES ==========")

        if "Contents" not in response:
            print("Bucket is empty.")
            logger.info("S3 bucket is empty")
            return

        for obj in response["Contents"]:
            print(
                f"File: {obj['Key']} | "
                f"Size: {obj['Size']} bytes"
            )

        print("=====================================")

        logger.info("S3 bucket files listed successfully")

    except (ClientError, BotoCoreError):
        print("Unable to list files. Check the application log.")
        logger.exception("Failed to list S3 files")


# ==========================================
# 6. VIEW FILE METADATA
# ==========================================

def view_metadata():

    file_name = input("Enter S3 file name: ").strip()

    if not file_name:
        print("File name cannot be empty!")
        logger.warning("Metadata request failed: Empty file name")
        return

    try:
        response = s3.head_object(
            Bucket=BUCKET_NAME,
            Key=file_name
        )

        print("\n========== FILE METADATA ==========")
        print(f"File Name: {file_name}")
        print(f"File Size: {response['ContentLength']} bytes")
        print(f"Last Modified: {response['LastModified']}")
        print(f"Content Type: {response.get('ContentType', 'Unknown')}")
        print(f"ETag: {response.get('ETag', 'Unknown')}")
        print("===================================")

        logger.info("Metadata retrieved successfully: %s", file_name)

    except ClientError as e:

        error_code = e.response.get("Error", {}).get("Code")

        if error_code in ["404", "NoSuchKey", "NotFound"]:
            print("Error: File not found in S3 bucket!")
            logger.warning("Metadata request: File not found - %s", file_name)

        else:
            print("Unable to retrieve metadata.")
            logger.exception("Metadata retrieval failed: %s", file_name)

    except BotoCoreError:
        print("AWS connection error.")
        logger.exception("AWS error while retrieving metadata")


# ==========================================
# 7. DELETE FILE
# ==========================================

def delete_file():

    file_name = input("Enter S3 file name to delete: ").strip()

    if not file_name:
        print("File name cannot be empty!")
        logger.warning("Delete failed: Empty file name")
        return

    confirmation = input(
        f"Are you sure you want to delete {file_name}? (yes/no): "
    ).strip().lower()

    if confirmation != "yes":
        print("Deletion cancelled.")
        logger.info("Deletion cancelled for: %s", file_name)
        return

    try:
        s3.delete_object(
            Bucket=BUCKET_NAME,
            Key=file_name
        )

        print(f"Successfully deleted {file_name}!")
        logger.info("File deleted successfully: %s", file_name)

    except (ClientError, BotoCoreError):
        print("Deletion failed. Check the application log.")
        logger.exception("Deletion failed: %s", file_name)


# ==========================================
# 8. MAIN MENU
# ==========================================

def main():

    logger.info("S3 File Manager application started")

    while True:

        print("\n========== AWS S3 FILE MANAGER ==========")
        print("1. Upload File")
        print("2. Download File")
        print("3. List Files")
        print("4. Delete File")
        print("5. View File Metadata")
        print("6. Exit")
        print("=========================================")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            upload_file()

        elif choice == "2":
            download_file()

        elif choice == "3":
            list_files()

        elif choice == "4":
            delete_file()

        elif choice == "5":
            view_metadata()

        elif choice == "6":
            print("Exiting S3 File Manager. Goodbye!")
            logger.info("S3 File Manager application stopped")
            break

        else:
            print("Invalid choice! Please select 1-6.")
            logger.warning("Invalid menu choice: %s", choice)


# ==========================================
# 9. APPLICATION ENTRY POINT
# ==========================================

if __name__ == "__main__":
    main()

