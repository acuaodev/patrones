"""
PATRÓN REPOSITORY: CRUD para contratos y beneficiarios.
"""

from typing import List, Optional
from sqlalchemy.orm import Session
from src.models import Beneficiario, Contrato, ContratoEstadoEnum


class ContratosRepository:
    def __init__(self, db: Session) -> None:
        self._db = db

    def get(self, contrato_id: int) -> Optional[Contrato]:
        return self._db.get(Contrato, contrato_id)

    def list(self, skip: int = 0, limit: int = 50) -> List[Contrato]:
        return (
            self._db.query(Contrato)
            .order_by(Contrato.created_at.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def list_por_vendedor(self, vendedor_id: int, skip: int = 0, limit: int = 50) -> List[Contrato]:
        return (
            self._db.query(Contrato)
            .filter(Contrato.vendedor_id == vendedor_id)
            .order_by(Contrato.created_at.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def create(self, contrato: Contrato) -> Contrato:
        self._db.add(contrato)
        self._db.commit()
        self._db.refresh(contrato)
        return contrato

    def actualizar_estado(
        self,
        contrato: Contrato,
        estado: ContratoEstadoEnum,
        supervisor_id: int,
        observaciones: Optional[str] = None,
    ) -> Contrato:
        contrato.estado = estado
        contrato.supervisor_id = supervisor_id
        if observaciones:
            contrato.observaciones = observaciones
        self._db.commit()
        self._db.refresh(contrato)
        return contrato
