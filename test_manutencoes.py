"""
Testes unitários do Easypred.
Execute com: pytest tests/
"""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from main import app
from app.database import Base, get_db

# Banco em memória exclusivo para testes
SQLALCHEMY_TEST_URL = "sqlite:///./test_easypred.db"

engine_test = create_engine(SQLALCHEMY_TEST_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine_test)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine_test)
    yield
    Base.metadata.drop_all(bind=engine_test)


client = TestClient(app)

PAYLOAD_BASE = {
    "titulo": "Troca de lâmpadas",
    "descricao": "Corredor do 3º andar",
    "data": "2024-06-15",
    "status": "pendente",
}


def criar_manutencao(payload=None):
    return client.post("/api/v1/manutencoes/", json=payload or PAYLOAD_BASE)


# ── Testes ────────────────────────────────────────────────────────────────────

def test_criar_manutencao():
    res = criar_manutencao()
    assert res.status_code == 201
    data = res.json()
    assert data["titulo"] == PAYLOAD_BASE["titulo"]
    assert data["id"] is not None


def test_listar_manutencoes():
    criar_manutencao()
    criar_manutencao({**PAYLOAD_BASE, "titulo": "Pintura fachada"})
    res = client.get("/api/v1/manutencoes/")
    assert res.status_code == 200
    assert len(res.json()) == 2


def test_buscar_por_id():
    criado = criar_manutencao().json()
    res = client.get(f"/api/v1/manutencoes/{criado['id']}")
    assert res.status_code == 200
    assert res.json()["id"] == criado["id"]


def test_buscar_id_inexistente():
    res = client.get("/api/v1/manutencoes/999")
    assert res.status_code == 404


def test_atualizar_manutencao():
    criado = criar_manutencao().json()
    res = client.put(
        f"/api/v1/manutencoes/{criado['id']}",
        json={"status": "em_andamento"},
    )
    assert res.status_code == 200
    assert res.json()["status"] == "em_andamento"


def test_deletar_manutencao():
    criado = criar_manutencao().json()
    res = client.delete(f"/api/v1/manutencoes/{criado['id']}")
    assert res.status_code == 204
    assert client.get(f"/api/v1/manutencoes/{criado['id']}").status_code == 404


def test_nao_deletar_em_andamento():
    criado = criar_manutencao().json()
    client.put(f"/api/v1/manutencoes/{criado['id']}", json={"status": "em_andamento"})
    res = client.delete(f"/api/v1/manutencoes/{criado['id']}")
    assert res.status_code == 409
