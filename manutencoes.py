from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.services.manutencao_service import ManutencaoService
from app.schemas.manutencao import ManutencaoCreate, ManutencaoUpdate, ManutencaoResponse

router = APIRouter(prefix="/manutencoes", tags=["Manutenções"])


def get_service(db: Session = Depends(get_db)) -> ManutencaoService:
    return ManutencaoService(db)


@router.get("/", response_model=list[ManutencaoResponse], summary="Listar manutenções")
def listar(
    skip: int = 0,
    limit: int = 100,
    service: ManutencaoService = Depends(get_service),
):
    """Retorna todas as manutenções cadastradas com paginação."""
    return service.listar(skip=skip, limit=limit)


@router.get("/{manutencao_id}", response_model=ManutencaoResponse, summary="Buscar por ID")
def buscar(
    manutencao_id: int,
    service: ManutencaoService = Depends(get_service),
):
    """Retorna uma manutenção específica pelo seu ID."""
    return service.buscar_por_id(manutencao_id)


@router.post(
    "/",
    response_model=ManutencaoResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Criar manutenção",
)
def criar(
    data: ManutencaoCreate,
    service: ManutencaoService = Depends(get_service),
):
    """Cria uma nova manutenção no sistema."""
    return service.criar(data)


@router.put("/{manutencao_id}", response_model=ManutencaoResponse, summary="Atualizar manutenção")
def atualizar(
    manutencao_id: int,
    data: ManutencaoUpdate,
    service: ManutencaoService = Depends(get_service),
):
    """Atualiza os dados de uma manutenção existente."""
    return service.atualizar(manutencao_id, data)


@router.delete(
    "/{manutencao_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Deletar manutenção",
)
def deletar(
    manutencao_id: int,
    service: ManutencaoService = Depends(get_service),
):
    """Remove uma manutenção do sistema."""
    service.deletar(manutencao_id)
