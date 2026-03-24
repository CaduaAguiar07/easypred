from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.repositories.manutencao_repository import ManutencaoRepository
from app.schemas.manutencao import ManutencaoCreate, ManutencaoUpdate, ManutencaoResponse
from app.models.manutencao import StatusManutencao
import logging

logger = logging.getLogger("easypred.service")


class ManutencaoService:

    def __init__(self, db: Session):
        self.repo = ManutencaoRepository(db)

    def listar(self, skip: int = 0, limit: int = 100) -> list[ManutencaoResponse]:
        return self.repo.get_all(skip=skip, limit=limit)

    def buscar_por_id(self, manutencao_id: int) -> ManutencaoResponse:
        manutencao = self.repo.get_by_id(manutencao_id)
        if not manutencao:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Manutenção com id={manutencao_id} não encontrada.",
            )
        return manutencao

    def criar(self, data: ManutencaoCreate) -> ManutencaoResponse:
        self._validar_data(data)
        return self.repo.create(data)

    def atualizar(self, manutencao_id: int, data: ManutencaoUpdate) -> ManutencaoResponse:
        manutencao = self.buscar_por_id(manutencao_id)

        # Regra: manutenção concluída não pode ser reaberta como pendente
        if (
            manutencao.status == StatusManutencao.concluida
            and data.status == StatusManutencao.pendente
        ):
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail="Manutenção concluída não pode ser revertida para pendente.",
            )

        return self.repo.update(manutencao, data)

    def deletar(self, manutencao_id: int) -> None:
        manutencao = self.buscar_por_id(manutencao_id)

        # Regra: manutenção em andamento não pode ser deletada diretamente
        if manutencao.status == StatusManutencao.em_andamento:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Cancele a manutenção antes de removê-la.",
            )

        self.repo.delete(manutencao)

    # ── Helpers ──────────────────────────────────────────────────────────────

    def _validar_data(self, data: ManutencaoCreate) -> None:
        if not data.titulo.strip():
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail="Título não pode ser vazio.",
            )
        logger.info("Validação de dados OK.")
