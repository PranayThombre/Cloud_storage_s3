# ☁️ AWS S3 Cloud File Storage & Management System Using Python and Boto3

A Python-based cloud file management application that integrates with **Amazon S3 using Boto3 (AWS SDK for Python)** to perform essential file operations such as uploading, downloading, listing, deleting files, and retrieving object metadata.

This project demonstrates practical experience with AWS cloud storage, Python automation, IAM permissions, AWS SDK integration, Linux administration, and cloud resource management.

Instead of storing files only on a local machine, this application uses Amazon S3 to store and manage files in the cloud. Users can perform different file operations through Python scripts while AWS handles the underlying object storage infrastructure.

---

## 📌 Project Overview

| Category | Details |
|---|---|
| Project Name | AWS S3 Cloud File Storage & Management System |
| Project Type | Cloud Computing / DevOps |
| Programming Language | Python |
| Cloud Provider | Amazon Web Services (AWS) |
| Storage Service | Amazon S3 |
| AWS SDK | Boto3 |
| Authentication | AWS Credential Provider Chain / IAM |
| Operating System | Ubuntu Linux |
| AWS Region | eu-west-1 (Ireland) |
| Storage Type | Object Storage |
| Application Type | Python CLI-based File Manager |

### 🎯 Project Objectives

The main objectives of this project are:

- Understand Amazon S3 and cloud object storage.
- Automate AWS S3 operations using Python.
- Integrate Python applications with AWS through Boto3.
- Upload local files to an S3 bucket.
- Download cloud files to a local system.
- List and manage objects stored in S3.
- Delete unwanted objects from the bucket.
- Retrieve file metadata such as size and last-modified date.
- Understand AWS IAM authentication and permissions.
- Practice Python-based cloud automation on Ubuntu EC2.

---

## ✨ Key Features

| Feature | Description |
|---|---|
| 📤 File Upload | Upload local files to Amazon S3 |
| 📥 File Download | Download S3 objects to the local system |
| 📋 List Files | Display all available objects in the bucket |
| 🗑️ Delete Files | Remove selected objects from S3 |
| 📊 File Metadata | Retrieve object size and last-modified information |
| 🔐 IAM Authentication | Access AWS resources through configured AWS credentials and IAM permissions |
| 🐍 Python Automation | Perform cloud operations using Boto3 |
| 📁 Local File Management | Organize source and downloaded files |
| 📝 Logging Directory | Maintain a dedicated directory for project logs |

---

## 🏗️ Architecture

This project uses Python as the application layer and Amazon S3 as the cloud storage layer.

### Architecture Diagram

```text
                  USER / ADMINISTRATOR
                          |
                          |
                          v
                 +-------------------+
                 |   UBUNTU / EC2    |
                 |                   |
                 |  Python Scripts   |
                 |  Boto3 SDK        |
                 +-------------------+
                          |
                          |
                  AWS API REQUESTS
                          |
                          v
                 +-------------------+
                 |    AWS IAM        |
                 |                   |
                 | Authentication    |
                 | Authorization     |
                 +-------------------+
                          |
                          |
                    AWS API ACCESS
                          |
                          v
                 +-------------------+
                 |   AMAZON S3       |
                 |                   |
                 | cloud-file-       |
                 | storage-pranay-   |
                 | 2026              |
                 |                   |
                 |   EU-WEST-1       |
                 +-------------------+
                          |
             +------------+------------+
             |            |            |
             v            v            v
          UPLOAD       DOWNLOAD      DELETE
             |            |            |
             v            v            v
          Local       downloads/    S3 Object
          Files        Directory     Removal
```

### 🔄 Project Workflow

1. The administrator executes a Python script on Ubuntu.
2. The Python application initializes the Boto3 S3 client.
3. Boto3 retrieves AWS credentials through the configured credential provider chain.
4. AWS IAM evaluates the permissions associated with the identity.
5. The Python application sends an API request to Amazon S3.
6. Amazon S3 processes the requested operation.
7. AWS returns a response to the Python application.
8. The application displays the result in the terminal.

---

## 🛠️ Technologies Used

### 1. Python

Python is used to automate S3 operations.

Responsibilities:

- File handling.
- Input validation.
- AWS service integration.
- Exception handling.
- Directory management.
- Automation of cloud storage operations.

### 2. Amazon S3

Amazon Simple Storage Service (S3) is an object storage service used to store and retrieve files.

In this project, S3 is used to:

- Store uploaded files.
- Retrieve stored objects.
- List available objects.
- Delete unwanted objects.
- Retrieve object metadata.

### 3. Boto3

Boto3 is the official AWS SDK for Python.

It allows Python applications to communicate with AWS services programmatically.

Important Boto3 methods used in this project:

| Boto3 Method | Purpose |
|---|---|
| `boto3.client()` | Creates an S3 client |
| `upload_file()` | Uploads a local file |
| `download_file()` | Downloads an S3 object |
| `list_objects_v2()` | Lists objects in a bucket |
| `head_object()` | Retrieves object metadata and checks existence |
| `delete_object()` | Deletes an S3 object |

### 4. AWS IAM

AWS Identity and Access Management controls access to AWS resources.

IAM determines which operations an AWS identity is allowed to perform.

For this project, appropriate permissions include:

- `s3:PutObject`
- `s3:GetObject`
- `s3:ListBucket`
- `s3:DeleteObject`

The permissions should be restricted to the required bucket and objects.

### 5. Ubuntu Linux / Amazon EC2

Ubuntu is used as the environment for executing Python scripts.

It provides experience with:

- Linux commands.
- Python environments.
- Package installation.
- AWS CLI.
- Application execution.
- Cloud troubleshooting.

---

## 📂 Project Repository Structure

```text
Cloud_storage_s3/
│
├── scripts/
│   ├── upload_file.py
│   ├── download_file.py
│   ├── list_files.py
│   └── delete_file.py
│
├── uploads/
│   └── test files for uploading
│
├── downloads/
│   └── downloaded S3 files
│
├── logs/
│   └── project log directory
│
└── requirements.txt
```

*The structure above highlights the main repository directories and verified script names. Add any additional metadata script filename to this tree if present in your latest version.*

### 📄 Important Files Explained

| File / Directory | Responsibility |
|---|---|
| `scripts/upload_file.py` | Validates and uploads local files to S3 |
| `scripts/download_file.py` | Downloads S3 objects into the local downloads directory |
| `scripts/list_files.py` | Lists objects and displays file sizes |
| `scripts/delete_file.py` | Checks object existence and deletes it |
| `uploads/` | Stores local files used for uploading |
| `downloads/` | Stores files downloaded from S3 |
| `logs/` | Dedicated directory for project logs |
| `requirements.txt` | Contains pinned Python and AWS SDK dependencies |

---

# 🚀 Installation and Configuration

## Prerequisites

Before starting the project, make sure you have:

- An AWS account.
- An Amazon S3 bucket.
- An Ubuntu EC2 instance or Ubuntu Linux environment.
- Python 3 installed.
- pip package manager.
- AWS CLI installed.
- Appropriate IAM permissions.
- Git installed.

---

## Step 1: Clone the GitHub Repository

Clone the repository:

```bash
git clone https://github.com/PranayThombre/Cloud_storage_s3.git
```

Navigate into the project:

```bash
cd Cloud_storage_s3
```

Check the repository:

```bash
ls -la
```

Check the scripts:

```bash
ls scripts/
```

## Step 2: Verify Python Installation

Check Python:

```bash
python3 --version
```

Check pip:

```bash
pip3 --version
```

If Python or pip is missing on Ubuntu:

```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv -y
```

## Step 3: Create a Python Virtual Environment

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate it:

```bash
source venv/bin/activate
```

After activation, your terminal should display:

```text
(venv)
```

A virtual environment isolates project dependencies from the system Python installation.

## Step 4: Install Project Dependencies

Install the dependencies:

```bash
pip install -r requirements.txt
```

The project uses the following pinned packages:

| Package | Purpose |
|---|---|
| boto3 | AWS SDK for Python |
| botocore | Low-level AWS service communication |
| jmespath | JSON response querying |
| python-dateutil | Date and time utilities |
| s3transfer | S3 transfer operations |
| six | Python compatibility utility |
| urllib3 | HTTP communication |

Verify Boto3:

```bash
pip show boto3
```

## Step 5: Install and Configure AWS CLI

Check whether AWS CLI is installed:

```bash
aws --version
```

If it is not installed, install AWS CLI v2 using the official AWS installation instructions.

For local development with an IAM user, configure credentials using:

```bash
aws configure
```

Provide:

```text
AWS Access Key ID
AWS Secret Access Key
Default region name: eu-west-1
Default output format: json
```

**Security recommendation:** For an EC2 deployment, prefer attaching an IAM role to the EC2 instance with the required S3 permissions. This allows Boto3 to obtain temporary credentials automatically without storing long-lived access keys on the instance.

Never upload AWS credentials to GitHub.

## Step 6: Verify AWS Configuration

Check the configured AWS identity:

```bash
aws sts get-caller-identity
```

Check the S3 bucket:

```bash
aws s3 ls s3://cloud-file-storage-pranay-2026
```

The configured identity must have permission to access the bucket.

---

# ☁️ AWS S3 Bucket Configuration

The project uses the following S3 bucket configuration:

| Configuration | Value |
|---|---|
| Bucket Name | `cloud-file-storage-pranay-2026` |
| AWS Region | `eu-west-1` |
| AWS Service | Amazon S3 |
| Storage Type | Object Storage |

### What is an S3 Bucket?

An S3 bucket is a container used to store objects in Amazon S3.

Each object consists of:

- Object key: The object's name or identifier.
- Object data: The actual file contents.
- Metadata: Information about the stored object.

For example:

```text
cloud-file-storage-pranay-2026/
│
├── index.html
├── test.txt
└── sample.pdf
```

The above represents example objects in the bucket, not a directory structure created by this project.

### What is an S3 Object?

An object is the individual file stored in an S3 bucket.

For example:

```text
Bucket: cloud-file-storage-pranay-2026

Object Key: test.txt
Object Size: 41 bytes
```

---

# ⚙️ Running the Project

All commands below should be executed from the repository's root directory.

## 1. 📤 Upload Files to Amazon S3

Run:

```bash
python scripts/upload_file.py
```

Enter the local file path when prompted.

Example:

```text
Enter file path to upload:

uploads/test.txt
```

The application:

1. Checks whether the file exists.
2. Extracts the filename.
3. Connects to Amazon S3 using Boto3.
4. Uploads the file to the configured bucket.
5. Displays the result.

The important implementation is:

```python
s3.upload_file(
    file_path,
    BUCKET_NAME,
    file_name
)
```

## 2. 📋 List Files Stored in S3

Run:

```bash
python scripts/list_files.py
```

The script uses:

```python
response = s3.list_objects_v2(
    Bucket=BUCKET_NAME
)
```

It retrieves the available objects and displays their names and sizes.

Example output:

```text
Files available in S3 bucket:

File: index.html | Size: 165 bytes
File: test.txt | Size: 41 bytes
```

If the bucket contains no objects, the application displays:

```text
No files found in S3 bucket.
```

## 3. 📥 Download Files from S3

Run:

```bash
python scripts/download_file.py
```

Enter the S3 object name:

```text
Enter S3 file name to download:

test.txt
```

The application creates the downloads directory if it does not exist.

It then downloads the selected object.

Important implementation:

```python
s3.download_file(
    BUCKET_NAME,
    file_name,
    download_path
)
```

Verify downloaded files:

```bash
ls downloads/
```

## 4. 🗑️ Delete Files from S3

Run:

```bash
python scripts/delete_file.py
```

Enter the object name:

```text
Enter S3 file name to delete:

test.txt
```

The script first checks whether the object exists using `head_object()`.

It then deletes the object using:

```python
s3.delete_object(
    Bucket=BUCKET_NAME,
    Key=file_name
)
```

This prevents the application from treating a missing object as a successful deletion.

**Warning:** Deletion can permanently remove the selected object unless bucket versioning or another recovery mechanism is configured.

## 5. 📊 Retrieve File Metadata

The project also includes a metadata operation that retrieves information about a selected S3 object.

Metadata can include:

| Property | Description |
|---|---|
| File Name | S3 object key |
| File Size | Object size in bytes |
| Last Modified | Date and time of the latest modification |

The underlying S3 API for retrieving object metadata is:

```python
response = s3.head_object(
    Bucket=BUCKET_NAME,
    Key=file_name
)
```

Example output from the completed project:

```text
========== FILE METADATA ==========

File Name: index.html
File Size: 165 bytes
Last Modified: 2026-12-04
```

---

# 🔐 AWS IAM Permissions

IAM is one of the most important AWS concepts demonstrated by this project.

IAM controls which AWS operations a user or EC2 instance can perform.

### Required Permissions

| IAM Permission | Purpose |
|---|---|
| `s3:PutObject` | Upload objects |
| `s3:GetObject` | Download objects |
| `s3:ListBucket` | List bucket objects |
| `s3:DeleteObject` | Delete objects |

`HeadObject` generally requires `s3:GetObject` permission for the requested object.

### Recommended IAM Policy

For this project's bucket, a least-privilege policy can be configured as follows.

Replace the AWS account details where appropriate if additional resource restrictions are needed.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "s3:ListBucket"
      ],
      "Resource": "arn:aws:s3:::cloud-file-storage-pranay-2026"
    },
    {
      "Effect": "Allow",
      "Action": [
        "s3:PutObject",
        "s3:GetObject",
        "s3:DeleteObject"
      ],
      "Resource": "arn:aws:s3:::cloud-file-storage-pranay-2026/*"
    }
  ]
}
```

### Why Use an IAM Role on EC2?

An IAM role allows EC2 to access AWS resources without manually storing long-term AWS access keys.

Advantages:

- Temporary credentials.
- Improved security.
- Easier credential rotation.
- Reduced risk of accidentally exposing credentials.
- Centralized permission management.

For a production-style deployment, attaching an IAM role to EC2 is preferable to hardcoding AWS access keys in Python scripts.

---



If you find this project useful, consider giving the repository a star!

