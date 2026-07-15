import json
import pytest
from unittest.mock import MagicMock, patch
from src.handlers import create_task, get_task, list_tasks, delete_task

@pytest.fixture
def mock_db_table():
    with patch('src.handlers.get_table') as mock_get_table:
        mock_table = MagicMock()
        mock_get_table.return_value = mock_table
        yield mock_table

def test_create_task_success(mock_db_table):
    # Mock de put_item
    mock_db_table.put_item.return_value = {}
    
    event = {
        'body': json.dumps({
            'title': 'Comprar café',
            'description': 'Café premium de Colombia'
        })
    }
    
    response = create_task(event, None)
    
    assert response['statusCode'] == 201
    body = json.loads(response['body'])
    assert 'id' in body
    assert body['title'] == 'Comprar café'
    assert body['description'] == 'Café premium de Colombia'
    assert body['status'] == 'PENDIENTE'
    mock_db_table.put_item.assert_called_once()

def test_create_task_missing_title(mock_db_table):
    event = {
        'body': json.dumps({
            'description': 'Sin título'
        })
    }
    
    response = create_task(event, None)
    
    assert response['statusCode'] == 400
    body = json.loads(response['body'])
    assert 'error' in body
    mock_db_table.put_item.assert_not_called()

def test_get_task_success(mock_db_table):
    mock_db_table.get_item.return_value = {
        'Item': {
            'id': 'test-id-123',
            'title': 'Comprar café',
            'description': 'Café premium',
            'status': 'PENDIENTE'
        }
    }
    
    event = {
        'pathParameters': {
            'id': 'test-id-123'
        }
    }
    
    response = get_task(event, None)
    
    assert response['statusCode'] == 200
    body = json.loads(response['body'])
    assert body['id'] == 'test-id-123'
    assert body['title'] == 'Comprar café'

def test_get_task_not_found(mock_db_table):
    mock_db_table.get_item.return_value = {}
    
    event = {
        'pathParameters': {
            'id': 'non-existent'
        }
    }
    
    response = get_task(event, None)
    
    assert response['statusCode'] == 404
    body = json.loads(response['body'])
    assert 'error' in body

def test_list_tasks(mock_db_table):
    mock_db_table.scan.return_value = {
        'Items': [
            {'id': '1', 'title': 'Task 1'},
            {'id': '2', 'title': 'Task 2'}
        ]
    }
    
    response = list_tasks({}, None)
    
    assert response['statusCode'] == 200
    body = json.loads(response['body'])
    assert len(body) == 2
    assert body[0]['title'] == 'Task 1'

def test_delete_task_success(mock_db_table):
    # Mock de get_item para confirmar existencia
    mock_db_table.get_item.return_value = {
        'Item': {'id': 'test-id-123', 'title': 'Test Task'}
    }
    mock_db_table.delete_item.return_value = {}
    
    event = {
        'pathParameters': {
            'id': 'test-id-123'
        }
    }
    
    response = delete_task(event, None)
    
    assert response['statusCode'] == 200
    body = json.loads(response['body'])
    assert 'message' in body
    mock_db_table.delete_item.assert_called_once_with(Key={'id': 'test-id-123'})
