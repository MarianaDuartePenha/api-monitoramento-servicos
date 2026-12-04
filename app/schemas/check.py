from datetime import datetime
from pydantic import BaseModel, ConfigDict


class CheckOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    servico_id: int
    status_code: int | None
    ok: bool
    latencia_ms: float | None
    erro: str | None
    criado_em: datetime


class ResumoOut(BaseModel):
    servico_id: int
    total_checks: int
    checks_ok: int
    disponibilidade_pct: float
    latencia_media_ms: float | None
