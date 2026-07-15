# Task Manager Serverless API (AWS + Python)

Este es un proyecto backend moderno que expone una API RESTful para la gestión de tareas, construido bajo el paradigma **Serverless** sobre AWS, utilizando el framework **Serverless Framework** y **Python**.

## 🏗️ Arquitectura del Sistema

El siguiente diagrama detalla cómo fluyen las peticiones HTTP a través de la infraestructura cloud de AWS:

```mermaid
graph TD
    Client["Client (Web/Mobile)"] -->|HTTP Request| APIGateway["AWS API Gateway"]
    APIGateway -->|POST /tasks| LambdaCreate["AWS Lambda (Create Task)"]
    APIGateway -->|GET /tasks| LambdaList["AWS Lambda (List Tasks)"]
    APIGateway -->|"GET /tasks/{id}"| LambdaGet["AWS Lambda (Get Task)"]
    APIGateway -->|"DELETE /tasks/{id}"| LambdaDelete["AWS Lambda (Delete Task)"]
    
    LambdaCreate -->|write| DynamoDB[("Amazon DynamoDB Table")]
    LambdaList -->|scan| DynamoDB
    LambdaGet -->|read| DynamoDB
    LambdaDelete -->|delete| DynamoDB
```

---

## 🛠️ Stack Tecnológico

*   **Lenguaje:** Python 3.11
*   **Plataforma Cloud:** AWS (Lambda, API Gateway, DynamoDB, IAM)
*   **Framework de Despliegue:** Serverless Framework (v3)
*   **Pruebas Unitarias:** Pytest + Unittest Mock

---

## ⚙️ Configuración y Ejecución Local

### Prerrequisitos
*   Node.js (para instalar Serverless Framework globalmente)
*   Python 3.11 o superior y `pip`

### 1. Clonar e Instalar Dependencias
```bash
# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# En Windows:
venv\Scripts\activate
# En macOS/Linux:
source venv/bin/activate

# Instalar dependencias del proyecto
pip install -r requirements.txt
```

### 2. Ejecutar Pruebas Unitarias
El proyecto cuenta con pruebas automatizadas que simulan el comportamiento de DynamoDB mediante mocks.
```bash
pytest -v
```

### 3. Ejecución Local (Serverless Offline)
Para probar las Lambda y API Gateway de forma local sin desplegar en AWS, puedes usar el plugin de **Serverless Offline**.

Instala Serverless globalmente:
```bash
npm install -g serverless
```
Instala el plugin localmente:
```bash
npm install --save-dev serverless-offline
```
Agrega el plugin a tu `serverless.yml`:
```yaml
plugins:
  - serverless-offline
```
Inicia el entorno local offline:
```bash
serverless offline
```
La API estará disponible en: `http://localhost:3000`

---

## 🚀 Despliegue en AWS

Configura tus credenciales de AWS CLI y ejecuta el comando de despliegue automático:

```bash
serverless deploy --stage dev --region us-east-1
```

Este comando creará automáticamente:
1.  La tabla de **Amazon DynamoDB**.
2.  Las funciones de **AWS Lambda**.
3.  El **API Gateway** con las rutas y CORS habilitados.
4.  Los roles **IAM** con permisos mínimos requeridos.
