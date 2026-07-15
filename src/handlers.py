import json
import uuid
from datetime import datetime
from src.db import get_table

def headers():
    return {
        'Content-Type': 'application/json',
        'Access-Control-Allow-Origin': '*',
        'Access-Control-Allow-Credentials': True,
    }

def create_task(event, context):
    try:
        body = json.loads(event.get('body', '{}'))
        title = body.get('title')
        description = body.get('description', '')
        
        if not title:
            return {
                'statusCode': 400,
                'headers': headers(),
                'body': json.dumps({'error': 'El campo "title" es requerido'})
            }
            
        task_id = str(uuid.uuid4())
        created_at = datetime.utcnow().isoformat()
        
        item = {
            'id': task_id,
            'title': title,
            'description': description,
            'status': 'PENDIENTE',
            'createdAt': created_at
        }
        
        table = get_table()
        table.put_item(Item=item)
        
        return {
            'statusCode': 201,
            'headers': headers(),
            'body': json.dumps(item)
        }
    except Exception as e:
        return {
            'statusCode': 500,
            'headers': headers(),
            'body': json.dumps({'error': str(e)})
        }

def get_task(event, context):
    try:
        path_parameters = event.get('pathParameters') or {}
        task_id = path_parameters.get('id')
        
        if not task_id:
            return {
                'statusCode': 400,
                'headers': headers(),
                'body': json.dumps({'error': 'El ID de la tarea es requerido en la ruta'})
            }
            
        table = get_table()
        response = table.get_item(Key={'id': task_id})
        item = response.get('Item')
        
        if not item:
            return {
                'statusCode': 404,
                'headers': headers(),
                'body': json.dumps({'error': f'Tarea con ID {task_id} no encontrada'})
            }
            
        return {
            'statusCode': 200,
            'headers': headers(),
            'body': json.dumps(item)
        }
    except Exception as e:
        return {
            'statusCode': 500,
            'headers': headers(),
            'body': json.dumps({'error': str(e)})
        }

def list_tasks(event, context):
    try:
        table = get_table()
        response = table.scan()
        items = response.get('Items', [])
        
        return {
            'statusCode': 200,
            'headers': headers(),
            'body': json.dumps(items)
        }
    except Exception as e:
        return {
            'statusCode': 500,
            'headers': headers(),
            'body': json.dumps({'error': str(e)})
        }

def delete_task(event, context):
    try:
        path_parameters = event.get('pathParameters') or {}
        task_id = path_parameters.get('id')
        
        if not task_id:
            return {
                'statusCode': 400,
                'headers': headers(),
                'body': json.dumps({'error': 'El ID de la tarea es requerido en la ruta'})
            }
            
        table = get_table()
        # Verificar primero si existe
        check = table.get_item(Key={'id': task_id})
        if not check.get('Item'):
            return {
                'statusCode': 404,
                'headers': headers(),
                'body': json.dumps({'error': f'Tarea con ID {task_id} no encontrada'})
            }
            
        table.delete_item(Key={'id': task_id})
        
        return {
            'statusCode': 200,
            'headers': headers(),
            'body': json.dumps({'message': f'Tarea con ID {task_id} eliminada exitosamente'})
        }
    except Exception as e:
        return {
            'statusCode': 500,
            'headers': headers(),
            'body': json.dumps({'error': str(e)})
        }
