"""
Modelos SQLModel para Auto y Venta
Define la estructura de las tablas en PostgreSQL
"""

from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List
from datetime import datetime
from pydantic import field_validator
import re


# ==================== MODELOS PARA AUTO ====================

class AutoBase(SQLModel):
    """Modelo base con campos comunes de Auto"""
    marca: str = Field(min_length=1, max_length=100, description="Marca del vehículo")
    modelo: str = Field(min_length=1, max_length=100, description="Modelo del vehículo")
    año: int = Field(description="Año de fabricación")
    numero_chasis: str = Field(
        unique=True, 
        min_length=1, 
        max_length=50,
        description="Número único de chasis"
    )

    @field_validator('año')
    @classmethod
    def validar_año(cls, v):
        """Valida que el año esté entre 1900 y año actual"""
        from datetime import datetime
        año_actual = datetime.now().year
        if v < 1900 or v > año_actual:
            raise ValueError(f'El año debe estar entre 1900 y {año_actual}')
        return v

    @field_validator('numero_chasis')
    @classmethod
    def validar_chasis(cls, v):
        """Valida que el número de chasis sea alfanumérico"""
        if not re.match(r'^[a-zA-Z0-9]+$', v):
            raise ValueError('El número de chasis debe ser alfanumérico')
        return v


class Auto(AutoBase, table=True):
    """Modelo de tabla Auto en la base de datos"""
    __tablename__ = "autos"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    # Relación con ventas
    ventas: List["Venta"] = Relationship(back_populates="auto")


class AutoCreate(AutoBase):
    """Modelo para crear un Auto (sin ID)"""
    pass


class AutoUpdate(SQLModel):
    """Modelo para actualizar un Auto (todos los campos opcionales)"""
    marca: Optional[str] = None
    modelo: Optional[str] = None
    año: Optional[int] = None
    numero_chasis: Optional[str] = None


class AutoResponse(AutoBase):
    """Modelo para respuesta de API"""
    id: int


class AutoResponseWithVentas(AutoResponse):
    """Modelo de Auto con sus ventas incluidas"""
    ventas: List["VentaResponse"] = []


# ==================== MODELOS PARA VENTA ====================

class VentaBase(SQLModel):
    """Modelo base con campos comunes de Venta"""
    nombre_comprador: str = Field(
        min_length=1, 
        max_length=100,
        description="Nombre del comprador"
    )
    precio: float = Field(gt=0, description="Precio de venta")
    auto_id: int = Field(foreign_key="autos.id", description="ID del auto vendido")
    fecha_venta: datetime = Field(description="Fecha y hora de la venta")

    @field_validator('precio')
    @classmethod
    def validar_precio(cls, v):
        """Valida que el precio sea positivo"""
        if v <= 0:
            raise ValueError('El precio debe ser mayor a 0')
        # Limitar a 2 decimales
        return round(v, 2)

    @field_validator('fecha_venta')
    @classmethod
    def validar_fecha(cls, v):
        """Valida que la fecha no sea futura"""
        if v > datetime.now():
            raise ValueError('La fecha no puede ser futura')
        return v


class Venta(VentaBase, table=True):
    """Modelo de tabla Venta en la base de datos"""
    __tablename__ = "ventas"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    # Relación con auto
    auto: Optional[Auto] = Relationship(back_populates="ventas")


class VentaCreate(VentaBase):
    """Modelo para crear una Venta (sin ID)"""
    pass


class VentaUpdate(SQLModel):
    """Modelo para actualizar una Venta (todos los campos opcionales)"""
    nombre_comprador: Optional[str] = None
    precio: Optional[float] = None
    auto_id: Optional[int] = None
    fecha_venta: Optional[datetime] = None


class VentaResponse(VentaBase):
    """Modelo para respuesta de API"""
    id: int


class VentaResponseWithAuto(VentaResponse):
    """Modelo de Venta con información del Auto"""
    auto: Optional[AutoResponse] = None