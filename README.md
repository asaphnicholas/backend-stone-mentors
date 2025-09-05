## Visão geral

Este repositório contém um backend em FastAPI estruturado em camadas, pronto para evolução. Há um endpoint de teste disponível em `/api/v1/test/ping`.

## Arquitetura

### Camadas
- **controllers**: expõem as rotas HTTP (FastAPI `APIRouter`).
- **services**: regras de negócio e orquestração.
- **repository**: acesso a dados (DB, APIs externas, etc.).
- **schemas**: contratos de entrada/saída (Pydantic).
- **routes.py**: registra os routers no app.
- **db**: base do SQLAlchemy, sessão, models e inicialização do banco.

### Estrutura de pastas (simplificada)
```text
api/
  v1/
    controllers/
      test_controller.py
    repository/
      test_repository.py
    schemas/
      test_schema.py
    services/
      test_service.py
    routes.py
db/
  base.py
  init_db.py
  session.py
  models/
main.py
requirements.txt
```

## Executando localmente

### Pré-requisitos
- Python 3.10+ (recomendado 3.11)
- pip

### 1) Criar e ativar o ambiente virtual

Windows (PowerShell):
```powershell
py -m venv .venv
./.venv/Scripts/Activate.ps1
```

Linux/macOS (bash/zsh):
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2) Atualizar pip e instalar dependências
```bash
python -m pip install -U pip
pip install -r requirements.txt
```

### 3) Rodar a aplicação (com reload)
```bash
uvicorn main:app --reload
```

- Aplicação: `http://localhost:8000`
- Documentação Swagger: `http://localhost:8000/docs`
- Documentação ReDoc: `http://localhost:8000/redoc`

## Endpoint de teste

- Método: `GET`
- URL: `/api/v1/test/ping`
- Resposta esperada:
```json
{ "message": "pong" }
```

Exemplo (curl):
```bash
curl http://localhost:8000/api/v1/test/ping
```

## Notas
- Variáveis de ambiente podem ser carregadas via `.env` (opcional) usando `python-dotenv`, se necessário.
- Para desenvolvimento, recomenda-se o `--reload` para hot-reload.
