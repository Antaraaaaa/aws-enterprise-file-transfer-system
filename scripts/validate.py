import os
import shutil
import sys
import subprocess

BASE_DIR = os.path.expanduser("~/file_transfer")

INCOMING = os.path.join(BASE_DIR, "incoming")
PROCESSED = os.path.join(BASE_DIR, "processed")
FAILED = os.path.join(BASE_DIR, "failed")

S3_BUCKET = "file-transfer-project-bucket-437287030240-ap-southeast-2-an"

# Check command-line arguments
if len(sys.argv) != 2:
    print("Usage: python3 validate.py <filename>")
    sys.exit(1)

filename = os.path.basename(sys.argv[1])

source = os.path.join(INCOMING, filename)

# Check whether the file exists
if not os.path.isfile(source):
    print("ERROR: File not found.")
    sys.exit(1)

# Check whether the file is empty
if os.path.getsize(source) == 0:
    print("ERROR: File is empty.")
    shutil.move(source, os.path.join(FAILED, filename))
    print("File moved to failed directory.")
    sys.exit(1)

# Validate file contents
try:
    with open(source, "r", encoding="utf-8") as file:
        content = file.read()

    if not content.strip():
        raise ValueError("File contains only whitespace.")

    # Move valid file to processed directory
    processed_file = os.path.join(PROCESSED, filename)
    shutil.move(source, processed_file)

    print("File validation successful.")
    print("File moved to processed directory.")

    # Upload processed file to S3 using AWS CLI
    s3_path = f"s3://{S3_BUCKET}/processed/{filename}"

    subprocess.run(
        ["aws", "s3", "cp", processed_file, s3_path, "--region", "ap-southeast-2"],
        check=True
    )

    print("File successfully uploaded to S3.")

except (OSError, UnicodeError, ValueError, subprocess.CalledProcessError) as error:
    print("Processing failed:", error)

    if os.path.exists(source):
        shutil.move(source, os.path.join(FAILED, filename))
        print("File moved to failed directory.")

    sys.exit(1)
