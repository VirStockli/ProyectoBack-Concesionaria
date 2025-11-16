"""
Endpoints para gestión de Autos
Define todas las rutas para operaciones CRUD de autos
"""

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session
from typing import List

from database import get_session
from models import (
    Auto, AutoCreate, AutoUpdate, AutoResponse, AutoResponseWithVentas
)
from repository import AutoRepository

# Crear router para autos
router = APIRouter(prefix="/autos", tags=["Autos"])


# ==================== CREATE ====================

@router.post("", response_model=AutoResponse, status_code=201, summary="Crear nuevo auto")
def crear_auto(
    auto_create: AutoCreate,
    session: Session = Depends(get_session)
):
    """
    Crear un nuevo auto en el inventario
    
    - **marca**: Marca del vehículo (requerido)
    - **modelo**: Modelo del vehículo (requerido)
    - **año**: Año de fabricación entre 1900 y año actual
    - **numero_chasis**: Número único de chasis (alfanumérico)
    
    Retorna el auto creado con su ID
    """
    repo = AutoRepository(session)
    
    # Validar que no exista un auto con el mismo número de chasis
    auto_existente = repo.get_by_chasis(auto_create.numero_chasis)
    if auto_existente:
        raise HTTPException(
            status_code=400,
            detail=f"Ya existe un auto con el número de chasis {auto_create.numero_chasis}"
        )
    
    auto = repo.create(auto_create)
    return auto


# ==================== READ ====================

@router.get("", response_model=List[AutoResponse], summary="Listar todos los autos")
def listar_autos(
    skip: int = Query(0, ge=0, description="Cantidad de registros a saltar"),
    limit: int = Query(10, ge=1, le=100, description="Cantidad de registros a retornar"),
    session: Session = Depends(get_session)
):
    """
    Obtener lista de todos los autos con paginación
    
    - **skip**: Cantidad de registros a saltar (por defecto 0)
    - **limit**: Cantidad máxima de registros (por defecto 10, máximo 100)
    
    Retorna lista paginada de autos
    """
    repo = AutoRepository(session)
    autos = repo.get_all(skip=skip, limit=limit)
    return autos


@router.get("/{auto_id}", response_model=AutoResponse, summary="Obtener auto por ID")
def obtener_auto(
    auto_id: int,
    session: Session = Depends(get_session)
):
    """
    Obtener un auto específico por su ID
    
    - **auto_id**: ID del auto a obtener
    
    Retorna los datos del auto o error 404 si no existe
    """
    repo = AutoRepository(session)
    auto = repo.get_by_id(auto_id)
    
    if not auto:
        raise HTTPException(
            status_code=404,
            detail=f"Auto con ID {auto_id} no encontrado"
        )
    
    return auto


@router.get("/chasis/{numero_chasis}", response_model=AutoResponse, summary="Buscar auto por número de chasis")
def obtener_auto_por_chasis(
    numero_chasis: str,
    session: Session = Depends(get_session)
):
    """
    Buscar un auto específico por su número de chasis
    
    - **numero_chasis**: Número de chasis del auto
    
    Retorna los datos del auto o error 404 si no existe
    """
    repo = AutoRepository(session)
    auto = repo.get_by_chasis(numero_chasis)
    
    if not auto:
        raise HTTPException(
            status_code=404,
            detail=f"Auto con número de chasis {numero_chasis} no encontrado"
        )
    
    return auto


@router.get("/{auto_id}/with-ventas", response_model=AutoResponseWithVentas, summary="Obtener auto con sus ventas")
def obtener_auto_con_ventas(
    auto_id: int,
    session: Session = Depends(get_session)
):
    """
    Obtener un auto específico incluyendo todas sus ventas
    
    - **auto_id**: ID del auto
    
    Retorna el auto con lista de ventas asociadas
    """
    repo = AutoRepository(session)
    auto = repo.get_by_id(auto_id)
    
    if not auto:
        raise HTTPException(
            status_code=404,
            detail=f"Auto con ID {auto_id} no encontrado"
        )
    
    return auto


# ==================== UPDATE ====================

@router.put("/{auto_id}", response_model=AutoResponse, summary="Actualizar auto")
def actualizar_auto(
    auto_id: int,
    auto_update: AutoUpdate,
    session: Session = Depends(get_session)
):
    """
    Actualizar un auto existente (actualización parcial)
    
    Solo los campos proporcionados serán actualizados
    
    - **auto_id**: ID del auto a actualizar
    - **marca**: Nueva marca (opcional)
    - **modelo**: Nuevo modelo (opcional)
    - **año**: Nuevo año (opcional)
    - **numero_chasis**: Nuevo número de chasis (opcional)
    
    Retorna el auto actualizado
    """
    repo = AutoRepository(session)
    
    # Verificar que existe el auto
    auto_existente = repo.get_by_id(auto_id)
    if not auto_existente:
        raise HTTPException(
            status_code=404,
            detail=f"Auto con ID {auto_id} no encontrado"
        )
    
    # Si se proporciona nuevo chasis, verificar que no exista otro
    if auto_update.numero_chasis and auto_update.numero_chasis != auto_existente.numero_chasis:
        auto_con_chasis = repo.get_by_chasis(auto_update.numero_chasis)
        if auto_con_chasis:
            raise HTTPException(
                status_code=400,
                detail=f"Ya existe otro auto con el número de chasis {auto_update.numero_chasis}"
            )
    
    auto = repo.update(auto_id, auto_update)
    return auto


# ==================== DELETE ====================

@router.delete("/{auto_id}", status_code=204, summary="Eliminar auto")
def eliminar_auto(
    auto_id: int,
    session: Session = Depends(get_session)
):
    """
    Eliminar un auto del inventario
    
    ⚠️ Advertencia: Al eliminar un auto, también se eliminarán todas sus ventas asociadas
    
    - **auto_id**: ID del auto a eliminar
    
    Retorna 204 No Content si se elimina correctamente
    """
    repo = AutoRepository(session)
    
    # Verificar que existe
    auto = repo.get_by_id(auto_id)
    if not auto:
        raise HTTPException(
            status_code=404,
            detail=f"Auto con ID {auto_id} no encontrado"
        )
    
    # Eliminar
    repo.delete(auto_id)