import os
import boto3

def get_table():
    """Retorna el recurso de la tabla DynamoDB configurada en las variables de entorno."""
    table_name = os.environ.get('TASKS_TABLE', 'tasks-table-dev')
    
    # Si estamos corriendo pruebas o de forma local con Serverless Offline,
    # podemos configurar el endpoint de DynamoDB Local.
    is_offline = os.environ.get('IS_OFFLINE') or os.environ.get('AWS_SAM_LOCAL')
    
    if is_offline:
        dynamodb = boto3.resource(
            'dynamodb',
            endpoint_url=os.environ.get('DYNAMODB_ENDPOINT', 'http://localhost:8000'),
            region_name='us-east-1'
        )
    else:
        dynamodb = boto3.resource('dynamodb')
        
    return dynamodb.Table(table_name)
