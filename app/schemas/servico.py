from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


class ServicoCreate(BaseModel):
    nome: str = Field(min_length=2, max_length=120)
    url: str = Field(min_length=8, max_length=500)
    ativo: bool = True


class ServicoOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    nome: str
    url: str
    ativo: bool
    criado_em: datetime
