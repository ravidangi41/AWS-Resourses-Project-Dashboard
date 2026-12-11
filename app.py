import os
from datetime import datetime, timezone
from flask import Flask, render_template, redirect, url_for, flash
import boto3
from botocore.exceptions import BotoCoreError, ClientError, NoCredentialsError

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "change-this-before-deployment")

AWS_REGION = os.getenv("AWS_REGION", "ap-south-1")


def aws_session():
    """Uses the standard AWS credential chain: environment, profile, or IAM role."""
    profile = os.getenv("AWS_PROFILE")
    if profile:
        return boto3.Session(profile_name=profile, region_name=AWS_REGION)
    return boto3.Session(region_name=AWS_REGION)


def collect_aws_resources():
    session = aws_session()
    ec2 = session.client("ec2")
    s3 = session.client("s3")
    iam = session.client("iam")

    instances = []
    reservations = ec2.describe_instances().get("Reservations", [])
    for reservation in reservations:
        for instance in reservation.get("Instances", []):
            tags = {tag["Key"]: tag["Value"] for tag in instance.get("Tags", [])}
            instances.append({
                "name": tags.get("Name", "No Name"),
                "id": instance.get("InstanceId", "-"),
                "type": instance.get("InstanceType", "-"),
                "state": instance.get("State", {}).get("Name", "unknown"),
                "az": instance.get("Placement", {}).get("AvailabilityZone", "-"),
            })

    vpcs = []
    for vpc in ec2.describe_vpcs().get("Vpcs", []):
        tags = {tag["Key"]: tag["Value"] for tag in vpc.get("Tags", [])}
        vpcs.append({
            "name": tags.get("Name", "No Name"),
            "id": vpc.get("VpcId", "-"),
            "cidr": vpc.get("CidrBlock", "-"),
            "state": vpc.get("State", "-"),
        })

    buckets = []
    for bucket in s3.list_buckets().get("Buckets", []):
        created = bucket.get("CreationDate")
        buckets.append({
            "name": bucket.get("Name", "-"),
            "created": created.strftime("%Y-%m-%d %H:%M UTC") if created else "-",
        })

    users = []
    paginator = iam.get_paginator("list_users")
    for page in paginator.paginate():
        for user in page.get("Users", []):
            created = user.get("CreateDate")
            users.append({
                "name": user.get("UserName", "-"),
                "created": created.strftime("%Y-%m-%d %H:%M UTC") if created else "-",
            })

    running = sum(1 for item in instances if item["state"] == "running")
    stopped = sum(1 for item in instances if item["state"] == "stopped")

    return {
        "account_id": session.client("sts").get_caller_identity().get("Account", "Unavailable"),
        "region": AWS_REGION,
        "checked_at": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
        "instances": instances,
        "vpcs": vpcs,
        "buckets": buckets,
        "users": users,
        "running": running,
        "stopped": stopped,
    }


@app.route("/")
def dashboard():
    try:
        data = collect_aws_resources()
        return render_template("dashboard.html", data=data, error=None)
    except NoCredentialsError:
        message = "AWS credentials were not found. Configure an AWS profile, environment credentials, or an EC2 IAM role."
    except ClientError as exc:
        error = exc.response.get("Error", {})
        message = f"AWS API error ({error.get('Code', 'Unknown')}): {error.get('Message', 'Request failed')}"
    except (BotoCoreError, Exception) as exc:
        message = f"Unable to load AWS resources: {exc}"

    return render_template("dashboard.html", data=None, error=message), 503


@app.route("/refresh")
def refresh():
    return redirect(url_for("dashboard"))


if __name__ == "__main__":
    # Local development only. Use a production WSGI server for deployment.
    app.run(host="127.0.0.1", port=int(os.getenv("PORT", "5000")), debug=False)
