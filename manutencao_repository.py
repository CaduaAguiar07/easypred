from sqlalchemy.orm import Session
from typing import Optional
from app.models.manutencao import Manutencao
from app.schemas.manutencao import ManutencaoCreate, ManutencaoUpdate
import logging

logger = logging.getLogger("easypred.repository")


class ManutencaoRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_all(self, skip: int = 0, limit: int = 100) -> list[Manutencao]:
        logger.info(f"Buscando manutenções: skip={skip}, limit={limit}")
        return self.db.query(Manutencao).offset(skip).limit(limit).all()

    def get_by_id(self, manutencao_id: int) -> Optional[Manutencao]:
        logger.info(f"Buscando manutenção id={manutencao_id}")
        return self.db.query(Manutencao).filter(Manutencao.id == manutencao_id).first()

    def create(self, data: ManutencaoCreate) -> Manutencao:
        manutencao = Manutencao(**data.model_dump())
        self.db.add(manutencao)
        self.db.commit()
        self.db.refresh(manutencao)
        logger.info(f"Manutenção criada: id={manutencao.id}")
        return manutencao

    def update(self, manutencao: Manutencao, data: ManutencaoUpdate) -> Manutencao:
        campos = data.model_dump(exclude_unset=True)
        for campo, valor in campos.items():
            setattr(manutencao, campo, valor)
        self.db.commit()
        self.db.refresh(manutencao)
        logger.info(f"Manutenção atualizada: id={manutencao.id}")
        return manutencao

    def delete(self, manutencao: Manutencao) -> None:
        self.db.delete(manutencao)
        self.db.commit()
        logger.info(f"Manutenção removida: id={manutencao.id}")
