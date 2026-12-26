# Cloud Lab 8 - Getting Started with Cost Estimation

**Student** TAK TOEK<br>
**Student ID** e20221669<br>
**Region** US West (Oregon) (`us-west-2`)

## Objective

Estimate the cost of running a three-tier web application for 12 months. An Application Load Balancer routes requests to Amazon EC2 instances, which use Amazon RDS for MySQL to store application data.

## Estimate

[View the public estimate in AWS Pricing Calculator](https://calculator.aws/#/estimate?id=d43bf69ae1a2c0b5954d361ca070f3210cd54aac)

[Download the AWS Pricing Calculator export](estimate.csv)

| Service | Monthly cost (USD) |
| --- | ---: |
| Elastic Load Balancing | 51.47 |
| Amazon EC2 | 32.19 |
| Amazon RDS for MySQL | 244.92 |
| **Total per month** | **328.58** |

**Upfront cost (USD)** 0.00<br>
**Total for the first 12 months (USD)** 3,942.96

![All three services in My Estimate](images/01-services-added.png)

## Application Load Balancer

The estimate uses one regional Application Load Balancer named `LoadBalancer`. Its capacity depends on the following traffic assumptions.

| Input | Value |
| --- | --- |
| Data processed for EC2 targets | 0.36 GB per hour |
| New connections | 100 per second |
| Average connection duration | 3 minutes |
| Requests | 400 per second |
| Rule evaluations | 20 per request |

![Application Load Balancer region and capacity inputs](images/02-load-balancer.png)

## Amazon EC2

The `EC2` workload uses Linux on On-Demand `t4g.small` instances. Daily spike traffic increases the baseline of one instance to two at peak times from Monday through Friday. The peak lasts 8 hours and 30 minutes each weekday.

Each instance uses a 30 GB General Purpose SSD (`gp3`) with default IOPS and throughput. Monthly internet traffic includes 50 GB inbound and 200 GB outbound.

![EC2 instance type, daily spike workload, pricing and storage](images/03-ec2.png)

## Amazon RDS for MySQL

The `Database` estimate includes one `db.m6g.large` Multi-AZ deployment with 100 GB of General Purpose SSD (`gp2`) storage. The estimate uses On-Demand pricing at 100% monthly utilization. It excludes RDS Proxy, additional backup storage and snapshot export.

## Cost summary

Amazon RDS for MySQL accounts for 74.5% of the monthly estimate. At USD 328.58 per month with no upfront charge, the estimated cost for the first year is USD 3,942.96 before taxes.

![Total estimated cost and cost by service](images/04-summary.png)

## CSV export and sharing

![CSV export confirmation and downloaded file](images/05-csv-export.png)

![Saved estimate and public link](images/06-share-link.png)
