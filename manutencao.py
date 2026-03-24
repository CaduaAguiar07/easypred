from sqlalchemy import Column, Integer, String, Date, Enum
from app.database import Base
import enum


class StatusManutencao(str, enum.Enum):
    pendente = "pendente"
    em_andamento = "em_andamento"
    concluida = "concluida"
    cancelada = "cancelada"


class Manutencao(Base):
    __tablename__ = "manutencoes"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    titulo = Column(String(150), nullable=False)
    descricao = Column(String(500), nullable=True)
    data = Column(Date, nullable=False)
    status = Column(
        Enum(StatusManutencao),
        nullable=False,
        default=StatusManutencao.pendente,
    )

    def __repr__(self):
        return f"<Manutencao id={self.id} titulo='{self.titulo}' status='{self.status}'>"
