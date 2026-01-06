import json
import boto3
import uuid

# DynamoDB setup
dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("getFunction")

def lambda_handler(event, context):

    # check body
    if not event.get("body"):
        return {
            "statusCode": 400,
            "body": json.dumps({"msg": "enter body properly"})
        }

    # parse JSON body
    body = json.loads(event["body"])
    name = body.get("name")
    age = body.get("age")

    # validation
    if not name or not age:
        return {
            "statusCode": 400,
            "body": json.dumps({"msg": "enter name and age properly"})
        }

    # generate userId
    userId = str(uuid.uuid4())

    # store in DynamoDB
    table.put_item(
        Item={
            "userId": userId,
            "name": name,
            "age": age
        }
    )

    # success response
    return {
        "statusCode": 200,
        "body": json.dumps({
            "msg": "success",
            "name": name,
            "age": age,
            "userId": userId
        })
    }
