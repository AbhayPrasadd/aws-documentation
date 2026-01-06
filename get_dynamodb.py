import json
import boto3

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("getFunction")

def lambda_handler(event, context):

    path = event.get("pathParameters")

    if not path or not path.get("id"):
        return {
            "statusCode": 400,
            "body": json.dumps({"msg": "userId missing in path"})
        }

    userId = path.get("id")

    response = table.get_item(
        Key={"userId": userId}
    )

    if "Item" not in response:
        return {
            "statusCode": 404,
            "body": json.dumps({"msg": "user not found"})
        }

    return {
        "statusCode": 200,
        "body": json.dumps(response["Item"], default=str)
    }
