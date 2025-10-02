from typing import List

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from src.auth.decorators import require_vendedor_or_supervisor
from src.database import get_db
from src.schemas import ClienteCreate, ClienteResponse
from src.utils.logger import audit_logger

from .repository import ClientesRepository

router = APIRouter(prefix="/clientes", tags=["Clientes"])


def _to_dict(payload):
    return payload.model_dump() if hasattr(payload, "model_dump") else payload.dict()


@router.post("", response_model=ClienteResponse, status_code=status.HTTP_201_CREATED)
async def crear_cliente(
    payload: ClienteCreate,
    db: Session = Depends(get_db),
    current_user = Depends(require_vendedor_or_supervisor),
) -> ClienteResponse:
    repo = ClientesRepository(db)
    existente = repo.get_by_documento(payload.documento)
    if existente:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="El cliente ya existe")

    cliente = repo.create(_to_dict(payload), creado_por_id=current_user.id if current_user else None)
    audit_logger.log_cliente_creado(cliente.id, cliente.documento, current_user.email if current_user else "sistema")
    return cliente


@router.get("", response_model=List[ClienteResponse])
async def listar_clientes(
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    db: Session = Depends(get_db),
    current_user = Depends(require_vendedor_or_supervisor),
) -> List[ClienteResponse]:
    repo = ClientesRepository(db)
    return repo.list(skip=skip, limit=limit)


@router.get("/{documento}", response_model=ClienteResponse)
async def obtener_cliente(
    documento: str,
    db: Session = Depends(get_db),
    current_user = Depends(require_vendedor_or_supervisor),
) -> ClienteResponse:
    repo = ClientesRepository(db)
    cliente = repo.get_by_documento(documento)
    if not cliente:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Cliente no encontrado")
    return cliente
