# Lab 6 – Processing Amazon S3 Events Using AWS Lambda

## Student Information

- Name: TAK TOEK
- Student ID: e20221669
- Date: 12 December 2026
- Region: US East (N. Virginia) – us-east-1

## 1. Objective

The objective of this lab is to use AWS Lambda to automatically
organize files uploaded to an S3 bucket based on their file
extensions and display the file counts in CloudWatch Logs.

## 2. AWS Resources

| Resource | Configuration |
|---|---|
| S3 Bucket | my-bucket-538101927775 |
| Lambda Function | educative-lambda-function |
| Runtime | Python 3.12 |
| Architecture | x86_64 |
| Execution Role | LabRole |
| Trigger | S3 PUT |
| Region | us-east-1 |

## 3. Implementation

First, I created an S3 bucket and a Lambda function using Python 3.12
with LabRole. I deployed the provided Python code and configured
an S3 PUT trigger to invoke the function whenever a file is uploaded.

The function reads the file extension, copies the file into its
corresponding folder, and deletes the original file. It then counts
the files in each folder and prints the results to CloudWatch Logs.

The PUT trigger prevents recursive invocation because the copy
operation generates a Copy event instead of a PUT event.

## 4. Results

### 4.1 S3 File Organization

I uploaded a file named Husky.jpg to the S3 bucket. The Lambda
function automatically moved it into the jpg/ folder.

- Original file: Husky.jpg
- New location: jpg/Husky.jpg
- File size: 125.6 KB

![S3 Organized Files](images/01-s3-organized.png)

### 4.2 CloudWatch Logs

I checked CloudWatch Logs to verify that the Lambda function
executed successfully.

The output was:

    We have 1 jpg file(s).

The result confirms that the function detected and counted
the uploaded JPG file correctly.

![CloudWatch Logs](images/02-cloudwatch-logs.png)

## 5. Source Code

The Lambda function source code is available in
[lambda_function.py](lambda_function.py).

## 6. Conclusion

In this lab, I learned how to configure an S3 trigger and use
AWS Lambda to process uploaded files automatically. I also
learned how to use CloudWatch Logs to verify the execution
of a Lambda function.