import json
import boto3
import uuid

s3 = boto3.client("s3")
BUCKET_NAME = "lambda-upload-demo-123"

def lambda_handler(event, context):

    if not event.get("body"):
        return {
            "statusCode": 400,
            "body": json.dumps({"msg": "body missing"})
        }

    data = json.loads(event["body"])

    file_name = f"uploads/{uuid.uuid4()}.json"

    s3.put_object(
        Bucket=BUCKET_NAME,
        Key=file_name,
        Body=json.dumps(data),
        ContentType="application/json"
    )

    return {
        "statusCode": 200,
        "body": json.dumps({
            "msg": "uploaded to s3",
            "file": file_name
        })
    }
