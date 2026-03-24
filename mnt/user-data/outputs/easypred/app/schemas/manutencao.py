from pydantic import BaseModel, Field
from datetime import date
from typing import Optional
from app.models.manutencao import StatusManutencao


class ManutencaoBase(BaseModel):
    titulo: str = Field(..., min_length=3, max_length=150, examples=["Troca de lâmpadas"])
    descricao: Optional[str] = Field(None, max_length=500, examples=["Corredor do 3º andar"])
    data: date = Field(..., examples=["2024-06-15"])
    status: StatusManutencao = Field(default=StatusManutencao.pendente)


class ManutencaoCreate(ManutencaoBase):
    pass


class ManutencaoUpdate(BaseModel):
    titulo: Optional[str] = Field(None, min_length=3, max_length=150)
    descricao: Optional[str] = Field(None, max_length=500)
    data: Optional[date] = None
    status: Optional[StatusManutencao] = None


class ManutencaoResponse(ManutencaoBase):
    id: int

    model_config = {"from_attributes": True}
