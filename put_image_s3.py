import json
import boto3
import base64
import uuid

s3 = boto3.client("s3")
BUCKET_NAME = "lambda-image-upload-demo"

def lambda_handler(event, context):

    if not event.get("body"):
        return {
            "statusCode": 400,
            "body": json.dumps({"msg": "body missing"})
        }

    body = json.loads(event["body"])

    image_base64 = body.get("image")

    if not image_base64:
        return {
            "statusCode": 400,
            "body": json.dumps({"msg": "image required"})
        }

    # decode base64 image
    image_bytes = base64.b64decode(image_base64)

    file_name = f"images/{uuid.uuid4()}.jpg"

    # upload to S3
    s3.put_object(
        Bucket=BUCKET_NAME,
        Key=file_name,
        Body=image_bytes,
        ContentType="image/jpeg"
    )

    return {
        "statusCode": 200,
        "body": json.dumps({
            "msg": "image uploaded",
            "file": file_name
        })
    }
