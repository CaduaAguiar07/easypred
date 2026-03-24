"""
Scheduler opcional para tarefas automáticas do Easypred.
Requer: pip install apscheduler

Para ativar, importe e chame start_scheduler() no main.py:
    from app.scheduler import start_scheduler
    start_scheduler()
"""

from apscheduler.schedulers.background import BackgroundScheduler
from app.database import SessionLocal
from app.models.manutencao import Manutencao, StatusManutencao
from datetime import date, timedelta
import logging

logger = logging.getLogger("easypred.scheduler")

scheduler = BackgroundScheduler()


def limpar_manutencoes_antigas(dias: int = 365) -> None:
    """Remove manutenções concluídas com mais de `dias` dias."""
    db = SessionLocal()
    try:
        limite = date.today() - timedelta(days=dias)
        antigas = (
            db.query(Manutencao)
            .filter(
                Manutencao.status == StatusManutencao.concluida,
                Manutencao.data < limite,
            )
            .all()
        )
        for m in antigas:
            db.delete(m)
        db.commit()
        logger.info(f"Limpeza concluída: {len(antigas)} registro(s) removido(s).")
    except Exception as e:
        logger.error(f"Erro na limpeza automática: {e}")
        db.rollback()
    finally:
        db.close()


def gerar_relatorio_diario() -> None:
    """Loga um resumo diário das manutenções por status."""
    db = SessionLocal()
    try:
        total = db.query(Manutencao).count()
        pendentes = db.query(Manutencao).filter(Manutencao.status == StatusManutencao.pendente).count()
        em_andamento = db.query(Manutencao).filter(Manutencao.status == StatusManutencao.em_andamento).count()
        concluidas = db.query(Manutencao).filter(Manutencao.status == StatusManutencao.concluida).count()
        logger.info(
            f"Relatório diário — total: {total} | pendentes: {pendentes} "
            f"| em andamento: {em_andamento} | concluídas: {concluidas}"
        )
    finally:
        db.close()


def start_scheduler() -> None:
    scheduler.add_job(limpar_manutencoes_antigas, "cron", hour=2, minute=0)
    scheduler.add_job(gerar_relatorio_diario, "cron", hour=7, minute=0)
    scheduler.start()
    logger.info("Scheduler iniciado.")
