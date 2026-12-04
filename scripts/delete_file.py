import boto3

BUCKET_NAME = "cloud-file-storage-pranay-2026"
REGION = "eu-west-1"

s3 = boto3.client("s3", region_name=REGION)

def delete_file(file_name):
    try:
        # Check whether the file exists
        s3.head_object(Bucket=BUCKET_NAME, Key=file_name)

        # Delete the file
        s3.delete_object(Bucket=BUCKET_NAME, Key=file_name)

        print(f"Successfully deleted {file_name} from S3!")

    except s3.exceptions.ClientError as e:
        error_code = e.response["Error"]["Code"]

        if error_code in ["404", "NoSuchKey", "NotFound"]:
            print("Error: File does not exist in S3!")
        else:
            print("Delete failed:", e)


if __name__ == "__main__":
    file_name = input("Enter S3 file name to delete: ")
    delete_file(file_name)
