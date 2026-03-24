from fastapi import FastAPI
from app.api.manutencoes import router as manutencoes_router
from app.database import init_db
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
)

app = FastAPI(
    title="Easypred API",
    description="Sistema de gestão de manutenções de condomínios",
    version="1.0.0",
)

app.include_router(manutencoes_router, prefix="/api/v1")


@app.on_event("startup")
def on_startup():
    init_db()
    logging.getLogger("easypred").info("Banco de dados inicializado.")


@app.get("/")
def root():
    return {"message": "Easypred API está no ar 🚀"}
