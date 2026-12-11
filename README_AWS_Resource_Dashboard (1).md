# AWS Resource Monitoring Dashboard

A web-based AWS resource monitoring dashboard built with **Python, Boto3, and Flask**. It fetches resource information from your AWS account and displays it in a clean dashboard.

## Features

- **EC2 Instances:** View instance name, ID, type, availability zone, and state.
- **VPCs:** View VPC name, VPC ID, CIDR block, and state.
- **S3 Buckets:** View bucket names and creation dates.
- **IAM Users:** View IAM usernames and creation dates.
- **Summary Cards:** See running EC2 instances, stopped EC2 instances, S3 bucket count, and IAM user count.
- **Refresh:** Fetch the latest resource information from AWS.

## Tech Stack

- Python
- Flask
- Boto3 (AWS SDK for Python)
- HTML and CSS
- AWS EC2, Amazon S3, AWS IAM, Amazon VPC, and AWS STS APIs

## Project Structure

```text
aws_resource_dashboard/
├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
└── templates/
    └── dashboard.html
```

## Prerequisites

- Python 3.10 or later
- An AWS account
- AWS CLI configured with an AWS identity that has the required read-only permissions

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-GITHUB-USERNAME/AWS-Resources-Project-Dashboard.git
cd AWS-Resources-Project-Dashboard
```

Replace `YOUR-GITHUB-USERNAME` with your GitHub username.

### 2. Create and activate a virtual environment

**Windows PowerShell**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure AWS credentials

The application uses the standard Boto3 credential provider chain. For local development, you can configure credentials with AWS CLI:

```bash
aws configure
```

Enter your AWS Access Key ID, Secret Access Key, default region (for example, `ap-south-1`), and output format when prompted.

Verify the configured identity:

```bash
aws sts get-caller-identity
```

Set the region for the dashboard.

**Windows PowerShell**

```powershell
$env:AWS_REGION="ap-south-1"
```

**Linux / macOS**

```bash
export AWS_REGION=ap-south-1
```

For a named AWS CLI profile, set `AWS_PROFILE` before running the app.

**Important:** Never paste AWS access keys or secret keys into `app.py`, README files, screenshots, or source control. Do not commit your `.aws/credentials` file or any real `.env` file. For deployment on AWS, prefer an IAM role instead of long-lived access keys.

### 5. Run the application

```bash
python app.py
```

Open the dashboard in your browser:

```text
http://127.0.0.1:5000/
```

Click **Refresh now** to fetch current resource information from AWS.

## Required AWS IAM Permissions

The AWS identity used by the dashboard needs permission to call these read-only actions:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "ec2:DescribeInstances",
        "ec2:DescribeVpcs",
        "s3:ListAllMyBuckets",
        "iam:ListUsers",
        "sts:GetCallerIdentity"
      ],
      "Resource": "*"
    }
  ]
}
```

Use a dedicated least-privilege identity and follow your organization's security policies. The dashboard does not need permission to start, stop, modify, or delete AWS resources.

## Region and Resource Scope

- EC2 instances and VPCs are listed for the configured AWS region.
- S3 bucket listing and IAM user listing are account-level/global operations.
- The AWS account ID is obtained through AWS STS.

## Troubleshooting

### `ModuleNotFoundError: No module named 'flask'` or `No module named 'boto3'`

Install dependencies using the same Python interpreter used to run the app:

```powershell
py -m pip install -r requirements.txt
```

### AWS credentials not found

Configure AWS CLI credentials or set up an appropriate IAM role, then verify with:

```bash
aws sts get-caller-identity
```

### Access denied

Check that the configured AWS identity has the required read-only IAM permissions listed above.

### No EC2 instances appear

Confirm that `AWS_REGION` is set to the region where your EC2 instances exist. EC2 and VPC data are regional.

## Security Notes

- This project is a **read-only resource viewer**.
- Do not commit access keys, secret keys, session tokens, `.env` files, or AWS credential files.
- Keep the dashboard private or protect it with authentication if it displays infrastructure details.
- The Flask development server is intended for local learning and testing, not direct public production use.
- Public deployment requires authentication, HTTPS, secure secret management, and production hosting configuration.

## Current Scope

This version displays EC2, S3, IAM, and VPC resource metadata. It does not currently provide CloudWatch metrics, billing analysis, email alerts, or resource-management actions.

## Author

Created as a hands-on Cloud and DevOps learning project to practice Python automation and AWS service integration.

## License

No license has been selected for this repository yet. Unless a license is added, standard copyright restrictions apply.
