# Project Architecture

## Overview

The project uses two Amazon EC2 Linux instances to implement a secure file transfer workflow.

## Components

- **Source EC2:** Generates or stores files before transfer.
- **Destination EC2:** Receives, validates and processes incoming files.
- **SFTP:** Transfers files securely between the instances.
- **Python:** Handles file validation and processing.
- **Amazon S3:** Archives successfully processed files.
- **AWS IAM:** Controls access to S3 resources.
- **Amazon CloudWatch:** Planned monitoring and logging component.

## File Processing

Files move through the following stages:

1. Source server outgoing directory.
2. Destination server incoming directory.
3. Validation and classification.
4. Processed or failed directory.
5. Amazon S3 archive for successfully processed files.

## Architecture Design

The system separates file generation, transfer and processing between two EC2 instances. This provides a simple environment for demonstrating secure file movement and operational troubleshooting.
