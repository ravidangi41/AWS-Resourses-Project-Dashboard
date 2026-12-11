# AWS Resource Dashboard (Python + Boto3 + Flask)

A read-only web dashboard that displays EC2 instances, VPCs, S3 buckets, IAM users, and summary counts.

## 1. Requirements
- Python 3.10+
- An AWS account
- AWS CLI configured with an identity that has read-only access to the resources below

## 2. Create a virtual environment

### Windows PowerShell
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Linux / macOS
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 3. Configure AWS credentials

Recommended: use AWS CLI / a named profile. Do not paste access keys into `app.py`.

```bash
aws configure
aws sts get-caller-identity
```

For a named profile:
```powershell
$env:AWS_PROFILE="default"
```

Set the region (PowerShell):
```powershell
$env:AWS_REGION="ap-south-1"
```

Linux/macOS:
```bash
export AWS_PROFILE=default
export AWS_REGION=ap-south-1
```

For deployment on AWS, prefer an IAM role attached to the compute service instead of static keys.

## 4. Minimum IAM permissions

Attach an appropriate read-only policy to the identity used by the app. The following actions are the minimum API actions this sample calls:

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

These permissions only read resource metadata. S3 bucket listing is account-wide; EC2 and VPC results are for the selected region. IAM users and S3 buckets are account/global resources.

## 5. Run the dashboard

```bash
python app.py
```

Open http://127.0.0.1:5000 in your browser. Press **Refresh now** to fetch fresh data from AWS.

## 6. Project structure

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

## Security notes
- Never commit AWS access keys, secret keys, or `.env` files to GitHub.
- Use a dedicated least-privilege IAM identity.
- This starter app is read-only; it does not start/stop/delete AWS resources.
- The built-in Flask server is for local learning only. For public deployment, use a production WSGI server, HTTPS, authentication, CSRF protection, and secret management.
- Do not expose this dashboard publicly without authentication. IAM user names and infrastructure IDs can be sensitive.
