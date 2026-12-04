# API de Monitoramento de Serviços

API para cadastrar serviços/URLs e registrar checks de saúde. Além do CRUD, ela faz um check HTTP de verdade no endpoint cadastrado e guarda histórico (status, latência, erro).

Coloquei autenticação JWT para separar os serviços por usuário e também deixei um workflow de CI no GitHub Actions rodando os testes.

## Principais recursos
- registro e login de usuário (JWT)
- cadastro de serviços para monitorar
- execução de check (`POST /servicos/{id}/checar`)
- histórico de checks
- resumo com taxa de disponibilidade e latência média

## Rotas
- `POST /auth/register`
- `POST /auth/login`
- `POST /servicos`
- `GET /servicos`
- `GET /servicos/{id}`
- `POST /servicos/{id}/checar`
- `GET /servicos/{id}/checks`
- `GET /servicos/{id}/resumo`

## Como rodar
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

A documentação fica em `http://localhost:8000/docs` (para rotas protegidas, use o token Bearer no Authorize).

## Testes
```bash
pytest -q
```

## Stack
Python, FastAPI, SQLAlchemy, JWT (python-jose), passlib/bcrypt, HTTPX, Pytest, Docker Compose, GitHub Actions.
