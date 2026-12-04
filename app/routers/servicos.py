from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.servico import Servico
from app.schemas.servico import ServicoCreate, ServicoOut
from app.schemas.check import CheckOut, ResumoOut
from app.security import get_current_user
from app.services.monitor_service import executar_check, resumo

router = APIRouter(prefix="/servicos", tags=["servicos"])


def _meu_servico(db: Session, servico_id: int, user_id: int) -> Servico:
    servico = db.get(Servico, servico_id)
    if not servico or servico.owner_id != user_id:
        raise HTTPException(status_code=404, detail="Serviço não encontrado")
    return servico


@router.post("", response_model=ServicoOut, status_code=201)
def criar(payload: ServicoCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    servico = Servico(**payload.model_dump(), owner_id=user.id)
    db.add(servico)
    db.commit()
    db.refresh(servico)
    return servico


@router.get("", response_model=list[ServicoOut])
def listar(db: Session = Depends(get_db), user=Depends(get_current_user)):
    return db.query(Servico).filter(Servico.owner_id == user.id).order_by(Servico.id.desc()).all()


@router.get("/{servico_id}", response_model=ServicoOut)
def buscar(servico_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    return _meu_servico(db, servico_id, user.id)


@router.post("/{servico_id}/checar", response_model=CheckOut)
async def checar(servico_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    servico = _meu_servico(db, servico_id, user.id)
    return await executar_check(db, servico)


@router.get("/{servico_id}/checks", response_model=list[CheckOut])
def checks(servico_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    servico = _meu_servico(db, servico_id, user.id)
    return list(reversed(servico.checks))[:100]


@router.get("/{servico_id}/resumo", response_model=ResumoOut)
def resumo_servico(servico_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    _meu_servico(db, servico_id, user.id)
    return resumo(db, servico_id)
