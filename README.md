# Easypred — Backend de Manutenções

Sistema CRUD para gestão de manutenções de condomínios, construído com FastAPI + SQLite.

## Estrutura do projeto

```
easypred/
├── main.py                          # Entry point da aplicação
├── requirements.txt
├── app/
│   ├── database.py                  # Configuração do banco SQLite
│   ├── scheduler.py                 # Tarefas automáticas (opcional)
│   ├── models/
│   │   └── manutencao.py            # Modelo SQLAlchemy
│   ├── schemas/
│   │   └── manutencao.py            # Schemas Pydantic (validação)
│   ├── repositories/
│   │   └── manutencao_repository.py # Operações CRUD no banco
│   ├── services/
│   │   └── manutencao_service.py    # Regras de negócio
│   └── api/
│       └── manutencoes.py           # Endpoints HTTP
└── tests/
    └── test_manutencoes.py          # Testes com pytest
```

## Instalação

```bash
pip install -r requirements.txt
```

## Executar

```bash
uvicorn main:app --reload
```

Acesse a documentação interativa em: http://localhost:8000/docs

## Endpoints

| Método | Rota                        | Descrição              |
|--------|-----------------------------|------------------------|
| GET    | /api/v1/manutencoes/        | Listar manutenções     |
| GET    | /api/v1/manutencoes/{id}    | Buscar por ID          |
| POST   | /api/v1/manutencoes/        | Criar manutenção       |
| PUT    | /api/v1/manutencoes/{id}    | Atualizar manutenção   |
| DELETE | /api/v1/manutencoes/{id}    | Deletar manutenção     |

## Status disponíveis

- `pendente`
- `em_andamento`
- `concluida`
- `cancelada`

## Testes

```bash
pytest tests/ -v
```

## Scheduler (opcional)

Para ativar tarefas automáticas (limpeza de registros antigos + relatório diário),
adicione no `main.py`:

```python
from app.scheduler import start_scheduler

@app.on_event("startup")
def on_startup():
    init_db()
    start_scheduler()
```
