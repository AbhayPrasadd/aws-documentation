import json
import boto3

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("getFunction")

def lambda_handler(event, context):

    response = table.scan()

    return {
        "statusCode": 200,
        "body": json.dumps(response.get("Items", []), default=str)
    }
