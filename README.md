# Concesionaria de Autos 🚗

Una API REST completa para la gestión de inventario de autos y registro de ventas, desarrollada con **FastAPI**, **SQLModel** y **PostgreSQL**.

## 📋 Tabla de Contenidos

- [Características](#características)
- [Estructura del Proyecto](#estructura-del-proyecto)
- [API Endpoints](#api-endpoints)
- [Ejemplos de Uso](#ejemplos-de-uso)
- [Troubleshooting](#troubleshooting)
- [Requisitos Previos](#requisitos-previos)
- [Instalación](#instalación)
- [Configuración](#configuración)
- [Ejecución](#ejecución)

## ✨ Características

### Entidades Principales

**Auto**
- Marca, modelo, año de fabricación
- Número de chasis único
- Relación con ventas realizadas
- Validaciones: año entre 1900 y año actual

**Venta**
- Nombre del comprador
- Precio de venta
- Fecha y hora de la transacción
- Referencia al auto vendido
- Validaciones: precio > 0, fecha no futura

### Funcionalidades de la API

- ✅ CRUD completo para Autos y Ventas
- ✅ Patrón Repository para acceso a datos
- ✅ Paginación en listados
- ✅ Búsquedas avanzadas (por marca, modelo, comprador)
- ✅ Relaciones entre entidades
- ✅ Validaciones robustas con Pydantic
- ✅ Documentación automática con Swagger UI
- ✅ Manejo de errores HTTP apropiado

## 📁 Estructura del Proyecto

```
proyecto-autos/
├── main.py              # Aplicación FastAPI principal
├── database.py          # Configuración de PostgreSQL
├── models.py            # Modelos SQLModel
├── repository.py        # Patrón Repository
├── autos.py            # Endpoints para Autos
├── ventas.py           # Endpoints para Ventas
├── requirements.txt    # Dependencias Python
├── .env                # Variables de entorno (crear)
├── .env.example        # Ejemplo de variables de entorno
├── .gitignore          # Archivos a ignorar en Git
└── README.md           # Este archivo
```

## 🔌 API Endpoints

### Endpoints de Autos

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| POST | `/autos` | Crear nuevo auto |
| GET | `/autos` | Listar todos los autos (con paginación) |
| GET | `/autos/{auto_id}` | Obtener un auto específico |
| PUT | `/autos/{auto_id}` | Actualizar un auto |
| DELETE | `/autos/{auto_id}` | Eliminar un auto |
| GET | `/autos/chasis/{numero_chasis}` | Buscar auto por número de chasis |
| GET | `/autos/{auto_id}/with-ventas` | Obtener auto con sus ventas |

### Endpoints de Ventas

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| POST | `/ventas` | Crear nueva venta |
| GET | `/ventas` | Listar todas las ventas (con paginación) |
| GET | `/ventas/{venta_id}` | Obtener una venta específica |
| PUT | `/ventas/{venta_id}` | Actualizar una venta |
| DELETE | `/ventas/{venta_id}` | Eliminar una venta |
| GET | `/ventas/auto/{auto_id}` | Listar ventas de un auto |
| GET | `/ventas/comprador/{nombre}` | Buscar ventas por comprador |
| GET | `/ventas/{venta_id}/with-auto` | Venta con información del auto |

## 📚 Ejemplos de Uso

### 1. Crear un Auto

**Request:**
```bash
curl -X POST "http://localhost:8000/autos" \
  -H "Content-Type: application/json" \
  -d '{
    "marca": "Toyota",
    "modelo": "Corolla",
    "año": 2023,
    "numero_chasis": "TOY2023COR001"
  }'
```

**Response (201 Created):**
```json
{
  "id": 1,
  "marca": "Toyota",
  "modelo": "Corolla",
  "año": 2023,
  "numero_chasis": "TOY2023COR001"
}
```

### 2. Listar Todos los Autos

**Request:**
```bash
# Sin paginación (todos)
curl "http://localhost:8000/autos"

# Con paginación
curl "http://localhost:8000/autos?skip=0&limit=10"
```

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "marca": "Toyota",
    "modelo": "Corolla",
    "año": 2023,
    "numero_chasis": "TOY2023COR001"
  },
  {
    "id": 2,
    "marca": "Ford",
    "modelo": "Focus",
    "año": 2022,
    "numero_chasis": "FOR2022FOC001"
  }
]
```

### 3. Obtener un Auto Específico

**Request:**
```bash
curl "http://localhost:8000/autos/1"
```

**Response (200 OK):**
```json
{
  "id": 1,
  "marca": "Toyota",
  "modelo": "Corolla",
  "año": 2023,
  "numero_chasis": "TOY2023COR001"
}
```

### 4. Actualizar un Auto

**Request:**
```bash
curl -X PUT "http://localhost:8000/autos/1" \
  -H "Content-Type: application/json" \
  -d '{
    "año": 2024
  }'
```

**Response (200 OK):**
```json
{
  "id": 1,
  "marca": "Toyota",
  "modelo": "Corolla",
  "año": 2024,
  "numero_chasis": "TOY2023COR001"
}
```

### 5. Eliminar un Auto

**Request:**
```bash
curl -X DELETE "http://localhost:8000/autos/1"
```

**Response (204 No Content)** - Sin cuerpo de respuesta

### 6. Crear una Venta

**Request:**
```bash
curl -X POST "http://localhost:8000/ventas" \
  -H "Content-Type: application/json" \
  -d '{
    "nombre_comprador": "Juan Pérez",
    "precio": 25000.00,
    "auto_id": 1,
    "fecha_venta": "2024-03-15T10:30:00"
  }'
```

**Response (201 Created):**
```json
{
  "id": 1,
  "nombre_comprador": "Juan Pérez",
  "precio": 25000.00,
  "auto_id": 1,
  "fecha_venta": "2024-03-15T10:30:00"
}
```

### 7. Listar Ventas de un Auto

**Request:**
```bash
curl "http://localhost:8000/ventas/auto/1"
```

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "nombre_comprador": "Juan Pérez",
    "precio": 25000.00,
    "auto_id": 1,
    "fecha_venta": "2024-03-15T10:30:00"
  }
]
```

### 8. Obtener Auto con sus Ventas

**Request:**
```bash
curl "http://localhost:8000/autos/1/with-ventas"
```

**Response (200 OK):**
```json
{
  "id": 1,
  "marca": "Toyota",
  "modelo": "Corolla",
  "año": 2023,
  "numero_chasis": "TOY2023COR001",
  "ventas": [
    {
      "id": 1,
      "nombre_comprador": "Juan Pérez",
      "precio": 25000.00,
      "fecha_venta": "2024-03-15T10:30:00"
    }
  ]
}
```

## 🐛 Troubleshooting

### Error: "psycopg2 or asyncpg driver not installed"

```bash
pip install psycopg2-binary
# o
pip install asyncpg
```

### Error: "connection refused" al conectar con PostgreSQL

1. Verificar que PostgreSQL está corriendo:
   ```bash
   # En Windows, buscar en servicios

2. Verificar las credenciales en `.env`

3. Verificar que el puerto 5432 está disponible

### Error: "database does not exist"

Crear la base de datos:
```bash
psql -U postgres -c "CREATE DATABASE autos_db;"
```

### Error: "ModuleNotFoundError: No module named 'fastapi'"

Verificar que el entorno virtual está activado:
```bash
# Windows
venv\Scripts\activate

Luego instalar dependencias:
```bash
pip install -r requirements.txt
```

### Error: "Address already in use" (Puerto 8000 ocupado)

Usar otro puerto:
```bash
uvicorn main:app --reload --port 8001
```

## 📖 Documentación Interactiva

FastAPI genera automáticamente documentación interactiva donde puedes:

1. Ver todos los endpoints disponibles
2. Probar la API directamente desde el navegador
3. Ver esquemas de peticiones y respuestas
4. Descargar la especificación OpenAPI

**Acceder en:**
- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

## 🔐 Configuración de Seguridad

**⚠️ Importante para Producción:**

1. Cambiar la `SECRET_KEY` en `.env` con una clave segura
2. Usar variables de entorno para credenciales sensibles
3. Configurar CORS según necesidad
4. Implementar rate limiting
5. Usar HTTPS en producción
6. Validar todas las entradas de usuario

## 📝 Validaciones Implementadas

### Auto
- ✓ Año entre 1900 y año actual
- ✓ Número de chasis único (no pueden repetirse)
- ✓ Número de chasis alfanumérico
- ✓ Marca y modelo no vacíos
- ✓ Máximo 100 caracteres en marca y modelo

### Venta
- ✓ Precio mayor a 0
- ✓ Nombre del comprador no vacío
- ✓ Máximo 100 caracteres en nombre
- ✓ Fecha no futura
- ✓ Auto debe existir antes de crear venta
- ✓ Máximo 2 decimales en precio

## 🧪 Testing

Para probar la API, puedes usar:

1. **Swagger UI** (http://localhost:8000/docs) - Interfaz visual interactiva
2. **cURL** - Línea de comandos
3. **Postman** - Cliente HTTP avanzado
4. **Thunder Client** - Extensión de VS Code

## 📚 Dependencias Principales

```
fastapi           # Framework web
uvicorn[standard] # Servidor ASGI
sqlmodel          # ORM con Pydantic
sqlalchemy        # Motor de base de datos
psycopg2-binary   # Driver PostgreSQL
python-dotenv     # Variables de entorno
pydantic          # Validación de datos
```

## 📄 Licencia

Proyecto educativo para Programación IV - Universidad Tecnológica Nacional

## 👨‍💻 Autor

Desarrollador: [María Virginia Stockli]
Email: [virstockl@gmail.com]
GitHub: [VirStockli]

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Para cambios importantes, abre un issue primero para discutir el cambio.

---

**¿Preguntas o problemas?** Revisa el archivo de troubleshooting o consulta la documentación oficial:
- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [SQLModel Docs](https://sqlmodel.tiangolo.com/)
- [PostgreSQL Docs](https://www.postgresql.org/docs/)

## 🔧 Requisitos Previos

Antes de comenzar, asegúrate de tener instalado:

### 1. **Python 3.7 o superior**
```bash
# Verificar instalación
python3 --version
```

### 2. **PostgreSQL** (12 o superior)

**En Windows:**
- Descargar desde: https://www.postgresql.org/download/windows/
- Instalar PostgreSQL y recordar la contraseña del usuario `postgres`
- Verificar que está corriendo en puerto 5432 (por defecto)

**En macOS:**
```bash
# Con Homebrew
brew install postgresql
brew services start postgresql
```

**En Linux (Ubuntu/Debian):**
```bash
sudo apt-get update
sudo apt-get install postgresql postgresql-contrib
sudo service postgresql start
```

**Verificar PostgreSQL:**
```bash
psql --version
```

### 3. **pip** (Gestor de paquetes de Python)
```bash
pip --version
# o
pip3 --version
```

### 4. **Git** (Opcional, para clonar el repositorio)
```bash
git --version
```

## 📦 Instalación

### Paso 1: Clonar o descargar el proyecto

```bash
# Si tienes Git
git clone <https://github.com/VirStockli/ProyectoBack-Concesionaria.git>
cd ProyectoBack-Concesionaria

# O descargar el ZIP y extraerlo
```

### Paso 2: Crear un entorno virtual

**En Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### Paso 3: Instalar las dependencias

```bash
pip install -r requirements.txt
```

### Paso 4: Crear la base de datos PostgreSQL

**Opción A: Usando psql (línea de comandos - utilizado)** 

```bash
# Conectarse a PostgreSQL como usuario postgres
psql -U postgres

# Dentro de psql, crear la base de datos:
CREATE DATABASE autos_db;

# Salir de psql
\q
```

**Opción B: Usando pgAdmin (interfaz gráfica)**

1. Abrir pgAdmin (se instala con PostgreSQL)
2. Conectar al servidor por defecto
3. Click derecho en "Databases" → "Create" → "Database"
4. Nombre: `autos_db`
5. Click en "Save"

### Paso 5: Configurar variables de entorno

Crear archivo `.env` en la raíz del proyecto:

```bash
# .env
DATABASE_URL=postgresql://postgres:admin@localhost:5432/autos_db
SECRET_KEY=admin
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

**Reemplaza:**
- `admin` con la contraseña de PostgreSQL que estableciste

## 🚀 Ejecución

### Iniciar el servidor

```bash
uvicorn main:app --reload
```

**Salida esperada:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Application startup complete
```

### Acceder a la aplicación

- **API en vivo:** http://localhost:8000
- **Documentación Swagger UI:** http://localhost:8000/docs
- **Documentación ReDoc:** http://localhost:8000/redoc

### Detener el servidor

Presiona `CTRL + C` en la terminal

### Desactivar el entorno virtual

```bash
deactivate
```



