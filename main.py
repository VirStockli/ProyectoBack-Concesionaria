"""
Aplicación FastAPI Principal
Punto de entrada de la API REST de Ventas de Autos
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

# Importar configuración y routers
from database import create_db_and_tables
from autos import router as autos_router
from ventas import router as ventas_router


# ==================== LIFESPAN EVENT ====================

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Evento de ciclo de vida de la aplicación
    Se ejecuta cuando la app inicia y termina
    """
    # Startup: Crear tablas en la base de datos
    print("🚀 Iniciando aplicación...")
    create_db_and_tables()
    print("✅ Base de datos inicializada")
    
    yield  # La app corre entre el startup y el shutdown
    
    # Shutdown: Limpiar recursos si es necesario
    print("🛑 Deteniendo aplicación...")


# ==================== CREAR APLICACIÓN ====================

app = FastAPI(
    title="API Gestión de Ventas de Autos",
    description="API REST para gestionar inventario de autos y registro de ventas",
    version="1.0.0",
    lifespan=lifespan
)


# ==================== CONFIGURAR CORS ====================

# Permitir solicitudes desde cualquier origen (para desarrollo)
# En producción, especificar los orígenes permitidos
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Cambiar en producción
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==================== REGISTRAR ROUTERS ====================

# Incluir routers de autos y ventas
app.include_router(autos_router)
app.include_router(ventas_router)


# ==================== ENDPOINTS RAÍZ ====================

@app.get("/", tags=["Root"])
def read_root():
    """
    Endpoint raíz - Bienvenida a la API
    """
    return {
        "mensaje": "Bienvenido a la API de Gestión de Ventas de Autos",
        "version": "1.0.0",
        "documentacion": {
            "swagger": "http://localhost:8000/docs",
            "redoc": "http://localhost:8000/redoc"
        }
    }


@app.get("/health", tags=["Health"])
def health_check():
    """
    Endpoint para verificar que la API está funcionando
    """
    return {
        "status": "ok",
        "mensaje": "La API está funcionando correctamente"
    }


# ==================== MANEJADOR DE ERRORES ====================

@app.exception_handler(ValueError)
async def value_error_handler(request, exc):
    """
    Manejador personalizado para errores de validación
    """
    return {
        "detail": str(exc),
        "type": "validation_error"
    }


# ==================== INFORMACIÓN DE LA APP ====================

if __name__ == "__main__":
    import uvicorn
    
    # Ejecutar el servidor
    # uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
    print("Para ejecutar la aplicación, usa:")
    print("uvicorn main:app --reload")