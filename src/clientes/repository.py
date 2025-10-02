from typing import List, Optional
from sqlalchemy.orm import Session
from src.models import Cliente


class ClientesRepository:
    def __init__(self, db: Session) -> None:
        self._db = db

    def get(self, cliente_id: int) -> Optional[Cliente]:
        return self._db.get(Cliente, cliente_id)

    def get_by_documento(self, documento: str) -> Optional[Cliente]:
        return (
            self._db.query(Cliente)
            .filter(Cliente.documento == documento)
            .first()
        )

    def create(self, data: dict, creado_por_id: Optional[int]) -> Cliente:
        cliente = Cliente(**data, creado_por_id=creado_por_id)
        self._db.add(cliente)
        self._db.commit()
        self._db.refresh(cliente)
        return cliente

    def list(self, skip: int = 0, limit: int = 100) -> List[Cliente]:
        return (
            self._db.query(Cliente)
            .offset(skip)
            .limit(limit)
            .all()
        )

    def delete(self, cliente: Cliente) -> None:
        self._db.delete(cliente)
        self._db.commit()
