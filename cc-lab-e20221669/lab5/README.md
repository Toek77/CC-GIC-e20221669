# Cloud Lab 5 — AWS Database Lab

## Student Information

- **Name:** Tak Toek
- **Student ID:** e20221669
- **Region:** US East (N. Virginia) — us-east-1

## 1. Objective

The objective of this lab is to deploy a social media web application on Amazon EC2 and integrate it with Amazon RDS MySQL, Amazon Aurora MySQL, DynamoDB, and Amazon S3.

## 2. Create a Security Group

I created a security group named `aws-database-options-security-group` with the following inbound rules:

| Type | Port | Source |
|---|---|---|
| SSH | 22 | Anywhere-IPv4 |
| Custom TCP | 8000 | Anywhere-IPv4 |
| Custom TCP | 5173 | Anywhere-IPv4 |

The default outbound rule allows all traffic.

![Security Group](Images/01-security-group.png)

## 3. Launch an EC2 Instance

I launched an EC2 instance to host the frontend and backend of the social media application.

### Configuration

- Instance name: `aws-database-options-lab-instance`
- AMI: Ubuntu Server 24.04 LTS
- Instance type: `t2.micro`
- Storage: 8 GiB gp3
- Security group: `aws-database-options-security-group`

I used a user data script to install the required software and clone the application repository.

![EC2 Instance](Images/02-ec2-running.png)

## 4. Create an S3 Bucket

I created an Amazon S3 bucket with the prefix `clab-imagestore` to store media files uploaded through the application.

I disabled Block Public Access and configured a bucket policy that allows public read access to objects for this lab.

![S3 Bucket](Images/03-s3-bucket.png)

## 5. Create an RDS MySQL Database

I created an Amazon RDS MySQL database to store the relationship between users and their posts.

### Configuration

- Database identifier: `aws-dbo-sql`
- Database engine: MySQL
- Instance class: `db.t4g.small`
- Storage: 20 GiB gp2
- Deployment: Single-AZ
- Database name: `educative_db`
- Master username: `admin`
- Enhanced Monitoring: Disabled

![RDS MySQL](Images/04-rds-sql.png)

I connected to the database through the EC2 terminal and created the following table:

```sql
USE educative_db;

CREATE TABLE user_post (
    id VARCHAR(255) PRIMARY KEY,
    username VARCHAR(255)
);
```

## 6. Create an Aurora MySQL Database

I created an Amazon Aurora MySQL database to store user account information.

### Configuration

- Cluster identifier: `aws-dbo-aurora`
- Database engine: Aurora MySQL
- Instance class: `db.t4g.medium`
- Cluster type: Provisioned
- Storage configuration: Aurora Standard
- Database name: `educative_db`
- Master username: `admin`
- Enhanced Monitoring: Disabled

![Aurora MySQL](Images/05-aurora-cluster.png)

I connected to the Aurora writer endpoint and created the following table:

```sql
USE educative_db;

CREATE TABLE users (
    email VARCHAR(255) PRIMARY KEY,
    username VARCHAR(255),
    password VARCHAR(255)
);
```

## 7. Create a DynamoDB Table

I created an Amazon DynamoDB table to store the details of user posts.

### Configuration

- Table name: `posts`
- Partition key: `post_id`
- Data type: String
- Table settings: Default

The table stores post IDs, titles, content, and optional media URLs.

![DynamoDB Table](Images/06-dynamodb-table.png)

## 8. Configure and Start the Application

I configured the `axiosConfig.js` file with the EC2 public IPv4 address and backend port 8000.

I also configured the `backend.py` file with the following information:

- Aurora writer and reader endpoints
- RDS MySQL endpoint
- Database credentials
- Temporary AWS credentials
- S3 bucket name

I started the application using the following commands:

```bash
cd /DatabaseOptions
source venv/bin/activate

cd /DatabaseOptions/socialmedia
npm start
```

The frontend runs on port 5173, and the FastAPI backend runs on port 8000.

![Application Startup](Images/07-app-start.png)

## 9. Access the Application

I successfully accessed the social media application through the EC2 public IPv4 address using port 5173.

Application URL:

```text
http://<EC2-PUBLIC-IP>:5173
```

![Application in Browser](Images/08-app-browser.png)

## 10. Conclusion

Through this lab, I gained practical experience in deploying a web application on AWS and integrating multiple database services.

I learned how to:

- Configure EC2 security groups.
- Launch and configure an EC2 instance.
- Create and configure an S3 bucket.
- Create and connect to RDS MySQL and Aurora MySQL databases.
- Create a DynamoDB table.
- Configure and deploy a React and FastAPI application.

This lab helped me understand how different AWS services work together in a cloud-based application.

## 10. Final Infrastructure

The final infrastructure consists of the following AWS resources:

- Amazon EC2 instance
- EC2 Security Group
- Amazon S3 bucket
- Amazon RDS MySQL database
- Amazon Aurora MySQL database
- Amazon DynamoDB table

![Final Infrastructure](Images/09-final-infrastructure.png)

## 11. Application Testing

I successfully registered a user account and signed in to the social media application.

I created a sample post containing a title, content, and an image attachment.

The application uses Aurora MySQL for user information, RDS MySQL for user-post relationships, DynamoDB for post details, and Amazon S3 for media storage.

![Signup and Sample Post](Images/10-signup-post.png)

## 12. Errors and Troubleshooting

### Signup and Login Failure

During application testing, both signup and login initially failed with a 500 Internal Server Error.


### Cause

After adding error logging to the backend, I identified the following MySQL authentication error:

```text
1045 (28000): Access denied for user 'admin'
(using password: YES)
```

The backend could not authenticate successfully with the Aurora MySQL database.

### Solution

- Checked the Aurora database connection settings.
- Corrected the Aurora authentication configuration in `backend.py`.
- Restarted the application using `npm start`.
- Tested the application again.

After troubleshooting, I was able to sign in successfully.
