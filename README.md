# AWS-Based Enterprise File Transfer System

## Project Overview

This project implements a simplified enterprise file transfer workflow using AWS EC2, Linux, SFTP, Python and Amazon S3.

The system transfers files securely between two EC2 instances, validates incoming files, classifies them based on basic checks and archives successfully processed files in Amazon S3.

## Architecture

- **Amazon EC2:** Source and destination Linux servers.
- **SSH/SFTP:** Secure file transfer between servers.
- **Python:** File validation and processing.
- **SHA-256:** File integrity verification through checksum comparison.
- **Amazon S3:** Storage for successfully processed files.
- **AWS IAM:** Role-based access to S3.
- **AWS CLI:** Uploading processed files to S3.

## Workflow

Files are automatically generated or placed in the source server's outgoing directory.
Files are transferred to the destination server using SFTP.
SHA-256 checksums are compared to verify file integrity.
Python validates incoming files.
Valid files are moved to the processed directory, while invalid files are moved to the failed directory.
Successfully processed files are uploaded to Amazon S3.
CloudWatch monitors infrastructure health and application activities.
Failed transfers and processing errors are logged and handled through recovery and retry mechanisms.

## Technologies Used

- AWS EC2
- Amazon S3
- AWS IAM
- Linux (Amazon Linux 2023)
- SSH and SFTP
- Python 3
- AWS CLI
- SHA-256

## Current Implementation Status

- [x] EC2 source and destination setup
- [x] SSH key-based authentication
- [x] SFTP file transfer
- [x] Python file validation
- [x] File classification
- [x] S3 integration
- [x] IAM role-based S3 access
- [ ] CloudWatch monitoring
- [ ] Automated file generation and transfer
- [ ] Failure recovery and retry handling


## Projct Objective

The objective is to demonstrate practical skills in AWS infrastructure management, Linux administration, secure file transfer, Python automation, cloud storage, monitoring, troubleshooting and production support.
This project is a simplified implementation inspired by enterprise managed file transfer workflows.
## Project Objective

To demonstrate practical skills in Linux administration, secure file transfer, Python scripting, AWS infrastructure, cloud storage and operational troubleshooting.
