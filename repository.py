"""
Patrón Repository para acceso a datos
Implementa las operaciones CRUD para Auto y Venta
"""

from sqlmodel import Session, select
from typing import List, Optional
from models import Auto, Venta, AutoCreate, AutoUpdate, VentaCreate, VentaUpdate


# ==================== REPOSITORY PARA AUTO ====================

class AutoRepository:
    """Repositorio para operaciones CRUD de Auto"""
    
    def __init__(self, session: Session):
        self.session = session
    
    def create(self, auto_create: AutoCreate) -> Auto:
        """
        Crear un nuevo auto
        
        Args:
            auto_create: Datos del auto a crear
            
        Returns:
            Auto creado con su ID
        """
        db_auto = Auto.from_orm(auto_create)
        self.session.add(db_auto)
        self.session.commit()
        self.session.refresh(db_auto)
        return db_auto
    
    def get_by_id(self, auto_id: int) -> Optional[Auto]:
        """
        Obtener un auto por ID
        
        Args:
            auto_id: ID del auto
            
        Returns:
            Auto encontrado o None
        """
        return self.session.get(Auto, auto_id)
    
    def get_all(self, skip: int = 0, limit: int = 10) -> List[Auto]:
        """
        Obtener todos los autos con paginación
        
        Args:
            skip: Cantidad de registros a saltar
            limit: Cantidad máxima de registros a retornar
            
        Returns:
            Lista de autos
        """
        statement = select(Auto).offset(skip).limit(limit)
        return self.session.exec(statement).all()
    
    def update(self, auto_id: int, auto_update: AutoUpdate) -> Optional[Auto]:
        """
        Actualizar un auto existente
        
        Args:
            auto_id: ID del auto a actualizar
            auto_update: Datos a actualizar
            
        Returns:
            Auto actualizado o None si no existe
        """
        db_auto = self.session.get(Auto, auto_id)
        if not db_auto:
            return None
        
        # Actualizar solo los campos que se proporcionen
        update_data = auto_update.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_auto, key, value)
        
        self.session.add(db_auto)
        self.session.commit()
        self.session.refresh(db_auto)
        return db_auto
    
    def delete(self, auto_id: int) -> bool:
        """
        Eliminar un auto
        
        Args:
            auto_id: ID del auto a eliminar
            
        Returns:
            True si se eliminó, False si no existe
        """
        db_auto = self.session.get(Auto, auto_id)
        if not db_auto:
            return False
        
        self.session.delete(db_auto)
        self.session.commit()
        return True
    
    def get_by_chasis(self, numero_chasis: str) -> Optional[Auto]:
        """
        Obtener un auto por número de chasis
        
        Args:
            numero_chasis: Número de chasis
            
        Returns:
            Auto encontrado o None
        """
        statement = select(Auto).where(Auto.numero_chasis == numero_chasis)
        return self.session.exec(statement).first()
    
    def get_by_marca(self, marca: str, skip: int = 0, limit: int = 10) -> List[Auto]:
        """
        Obtener autos por marca (búsqueda parcial)
        
        Args:
            marca: Marca a buscar
            skip: Cantidad de registros a saltar
            limit: Cantidad máxima de registros
            
        Returns:
            Lista de autos que coinciden
        """
        statement = select(Auto).where(
            Auto.marca.ilike(f"%{marca}%")
        ).offset(skip).limit(limit)
        return self.session.exec(statement).all()


# ==================== REPOSITORY PARA VENTA ====================

class VentaRepository:
    """Repositorio para operaciones CRUD de Venta"""
    
    def __init__(self, session: Session):
        self.session = session
    
    def create(self, venta_create: VentaCreate) -> Venta:
        """
        Crear una nueva venta
        
        Args:
            venta_create: Datos de la venta a crear
            
        Returns:
            Venta creada con su ID
        """
        db_venta = Venta.from_orm(venta_create)
        self.session.add(db_venta)
        self.session.commit()
        self.session.refresh(db_venta)
        return db_venta
    
    def get_by_id(self, venta_id: int) -> Optional[Venta]:
        """
        Obtener una venta por ID
        
        Args:
            venta_id: ID de la venta
            
        Returns:
            Venta encontrada o None
        """
        return self.session.get(Venta, venta_id)
    
    def get_all(self, skip: int = 0, limit: int = 10) -> List[Venta]:
        """
        Obtener todas las ventas con paginación
        
        Args:
            skip: Cantidad de registros a saltar
            limit: Cantidad máxima de registros a retornar
            
        Returns:
            Lista de ventas
        """
        statement = select(Venta).offset(skip).limit(limit)
        return self.session.exec(statement).all()
    
    def update(self, venta_id: int, venta_update: VentaUpdate) -> Optional[Venta]:
        """
        Actualizar una venta existente
        
        Args:
            venta_id: ID de la venta a actualizar
            venta_update: Datos a actualizar
            
        Returns:
            Venta actualizada o None si no existe
        """
        db_venta = self.session.get(Venta, venta_id)
        if not db_venta:
            return None
        
        # Actualizar solo los campos que se proporcionen
        update_data = venta_update.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_venta, key, value)
        
        self.session.add(db_venta)
        self.session.commit()
        self.session.refresh(db_venta)
        return db_venta
    
    def delete(self, venta_id: int) -> bool:
        """
        Eliminar una venta
        
        Args:
            venta_id: ID de la venta a eliminar
            
        Returns:
            True si se eliminó, False si no existe
        """
        db_venta = self.session.get(Venta, venta_id)
        if not db_venta:
            return False
        
        self.session.delete(db_venta)
        self.session.commit()
        return True
    
    def get_by_auto_id(self, auto_id: int, skip: int = 0, limit: int = 10) -> List[Venta]:
        """
        Obtener todas las ventas de un auto específico
        
        Args:
            auto_id: ID del auto
            skip: Cantidad de registros a saltar
            limit: Cantidad máxima de registros
            
        Returns:
            Lista de ventas del auto
        """
        statement = select(Venta).where(
            Venta.auto_id == auto_id
        ).offset(skip).limit(limit)
        return self.session.exec(statement).all()
    
    def get_by_comprador(self, nombre: str, skip: int = 0, limit: int = 10) -> List[Venta]:
        """
        Obtener ventas por nombre del comprador (búsqueda parcial)
        
        Args:
            nombre: Nombre del comprador a buscar
            skip: Cantidad de registros a saltar
            limit: Cantidad máxima de registros
            
        Returns:
            Lista de ventas que coinciden
        """
        statement = select(Venta).where(
            Venta.nombre_comprador.ilike(f"%{nombre}%")
        ).offset(skip).limit(limit)
        return self.session.exec(statement).all()