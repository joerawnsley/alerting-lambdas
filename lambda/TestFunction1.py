import json, boto3

print('Loading function')
lambda_client = boto3.client('lambda')

def lambda_handler(event, context):

    print(event['key1'])
        
    lambda_client.invoke(
        FunctionName='testFunction2',
        InvocationType='Event',
        Payload=json.dumps(event)
    )
    
    return {"status": "triggered"}

    raise Exception('Something went wrong')
