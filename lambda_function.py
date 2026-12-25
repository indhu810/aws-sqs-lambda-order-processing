import json


def lambda_handler(event, context):
    for record in event['Records']:
        message = record['body']
        print("Order received by Indhu Lambda:", message)
    return {'statusCode': 200, 'body': json.dumps('Order processed')}
