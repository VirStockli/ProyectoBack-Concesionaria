"""
Endpoints para gestión de Ventas
Define todas las rutas para operaciones CRUD de ventas
"""

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session
from typing import List

from database import get_session
from models import (
    Venta, VentaCreate, VentaUpdate, VentaResponse, VentaResponseWithAuto
)
from repository import VentaRepository, AutoRepository

# Crear router para ventas
router = APIRouter(prefix="/ventas", tags=["Ventas"])


# ==================== CREATE ====================

@router.post("", response_model=VentaResponse, status_code=201, summary="Crear nueva venta")
def crear_venta(
    venta_create: VentaCreate,
    session: Session = Depends(get_session)
):
    """
    Registrar una nueva venta de auto
    
    - **nombre_comprador**: Nombre completo del comprador (requerido)
    - **precio**: Precio de venta (debe ser > 0)
    - **auto_id**: ID del auto siendo vendido (debe existir)
    - **fecha_venta**: Fecha y hora de la venta (no puede ser futura)
    
    Retorna la venta creada con su ID
    """
    auto_repo = AutoRepository(session)
    venta_repo = VentaRepository(session)
    
    # Validar que el auto existe
    auto = auto_repo.get_by_id(venta_create.auto_id)
    if not auto:
        raise HTTPException(
            status_code=404,
            detail=f"Auto con ID {venta_create.auto_id} no encontrado"
        )
    
    # Crear la venta
    venta = venta_repo.create(venta_create)
    return venta


# ==================== READ ====================

@router.get("", response_model=List[VentaResponse], summary="Listar todas las ventas")
def listar_ventas(
    skip: int = Query(0, ge=0, description="Cantidad de registros a saltar"),
    limit: int = Query(10, ge=1, le=100, description="Cantidad de registros a retornar"),
    session: Session = Depends(get_session)
):
    """
    Obtener lista de todas las ventas con paginación
    
    - **skip**: Cantidad de registros a saltar (por defecto 0)
    - **limit**: Cantidad máxima de registros (por defecto 10, máximo 100)
    
    Retorna lista paginada de ventas
    """
    repo = VentaRepository(session)
    ventas = repo.get_all(skip=skip, limit=limit)
    return ventas


@router.get("/{venta_id}", response_model=VentaResponse, summary="Obtener venta por ID")
def obtener_venta(
    venta_id: int,
    session: Session = Depends(get_session)
):
    """
    Obtener una venta específica por su ID
    
    - **venta_id**: ID de la venta a obtener
    
    Retorna los datos de la venta o error 404 si no existe
    """
    repo = VentaRepository(session)
    venta = repo.get_by_id(venta_id)
    
    if not venta:
        raise HTTPException(
            status_code=404,
            detail=f"Venta con ID {venta_id} no encontrada"
        )
    
    return venta


@router.get("/auto/{auto_id}", response_model=List[VentaResponse], summary="Obtener ventas de un auto")
def obtener_ventas_por_auto(
    auto_id: int,
    skip: int = Query(0, ge=0, description="Cantidad de registros a saltar"),
    limit: int = Query(10, ge=1, le=100, description="Cantidad de registros a retornar"),
    session: Session = Depends(get_session)
):
    """
    Obtener todas las ventas de un auto específico
    
    - **auto_id**: ID del auto
    - **skip**: Cantidad de registros a saltar
    - **limit**: Cantidad máxima de registros
    
    Retorna lista de ventas del auto o error 404 si el auto no existe
    """
    auto_repo = AutoRepository(session)
    venta_repo = VentaRepository(session)
    
    # Validar que el auto existe
    auto = auto_repo.get_by_id(auto_id)
    if not auto:
        raise HTTPException(
            status_code=404,
            detail=f"Auto con ID {auto_id} no encontrado"
        )
    
    ventas = venta_repo.get_by_auto_id(auto_id, skip=skip, limit=limit)
    return ventas


@router.get("/comprador/{nombre}", response_model=List[VentaResponse], summary="Buscar ventas por comprador")
def buscar_ventas_por_comprador(
    nombre: str,
    skip: int = Query(0, ge=0, description="Cantidad de registros a saltar"),
    limit: int = Query(10, ge=1, le=100, description="Cantidad de registros a retornar"),
    session: Session = Depends(get_session)
):
    """
    Buscar ventas por nombre del comprador (búsqueda parcial)
    
    - **nombre**: Nombre del comprador a buscar
    - **skip**: Cantidad de registros a saltar
    - **limit**: Cantidad máxima de registros
    
    Retorna lista de ventas que coinciden con el nombre
    """
    repo = VentaRepository(session)
    ventas = repo.get_by_comprador(nombre, skip=skip, limit=limit)
    return ventas


@router.get("/{venta_id}/with-auto", response_model=VentaResponseWithAuto, summary="Obtener venta con datos del auto")
def obtener_venta_con_auto(
    venta_id: int,
    session: Session = Depends(get_session)
):
    """
    Obtener una venta específica incluyendo información del auto vendido
    
    - **venta_id**: ID de la venta
    
    Retorna la venta con datos completos del auto
    """
    repo = VentaRepository(session)
    venta = repo.get_by_id(venta_id)
    
    if not venta:
        raise HTTPException(
            status_code=404,
            detail=f"Venta con ID {venta_id} no encontrada"
        )
    
    return venta


# ==================== UPDATE ====================

@router.put("/{venta_id}", response_model=VentaResponse, summary="Actualizar venta")
def actualizar_venta(
    venta_id: int,
    venta_update: VentaUpdate,
    session: Session = Depends(get_session)
):
    """
    Actualizar una venta existente (actualización parcial)
    
    Solo los campos proporcionados serán actualizados
    
    - **venta_id**: ID de la venta a actualizar
    - **nombre_comprador**: Nuevo nombre (opcional)
    - **precio**: Nuevo precio (opcional)
    - **auto_id**: Nuevo ID de auto (opcional)
    - **fecha_venta**: Nueva fecha (opcional)
    
    Retorna la venta actualizada
    """
    auto_repo = AutoRepository(session)
    venta_repo = VentaRepository(session)
    
    # Verificar que existe la venta
    venta_existente = venta_repo.get_by_id(venta_id)
    if not venta_existente:
        raise HTTPException(
            status_code=404,
            detail=f"Venta con ID {venta_id} no encontrada"
        )
    
    # Si se proporciona nuevo auto_id, verificar que existe
    if venta_update.auto_id and venta_update.auto_id != venta_existente.auto_id:
        auto = auto_repo.get_by_id(venta_update.auto_id)
        if not auto:
            raise HTTPException(
                status_code=404,
                detail=f"Auto con ID {venta_update.auto_id} no encontrado"
            )
    
    venta = venta_repo.update(venta_id, venta_update)
    return venta


# ==================== DELETE ====================

@router.delete("/{venta_id}", status_code=204, summary="Eliminar venta")
def eliminar_venta(
    venta_id: int,
    session: Session = Depends(get_session)
):
    """
    Eliminar una venta del registro
    
    - **venta_id**: ID de la venta a eliminar
    
    Retorna 204 No Content si se elimina correctamente
    """
    repo = VentaRepository(session)
    
    # Verificar que existe
    venta = repo.get_by_id(venta_id)
    if not venta:
        raise HTTPException(
            status_code=404,
            detail=f"Venta con ID {venta_id} no encontrada"
        )
    
    # Eliminar
    repo.delete(venta_id)