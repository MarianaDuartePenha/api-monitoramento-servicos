# API de Monitoramento de Serviços

Projeto 5/5 do portfólio de APIs REST em Python — nível **avançado**.

API REST para cadastro de serviços, registro de checagens de saúde (health checks), histórico e resumo de disponibilidade. Inclui autenticação JWT, camadas de serviço, testes e pipeline CI.

## Stack
- Python 3.12 + FastAPI
- SQLAlchemy + SQLite (compatível com PostgreSQL)
- JWT (python-jose) + hash de senha (passlib/bcrypt)
- Pytest + HTTPX
- Docker Compose + GitHub Actions (CI)

## Funcionalidades
- Cadastro/login de usuários (JWT)
- CRUD de serviços monitorados (nome, URL, intervalo)
- Registro manual de check (status, latência, código HTTP)
- Disparo de check real via HTTP (`POST /servicos/{id}/checar`)
- Histórico de checks por serviço
- Resumo: taxa de sucesso e latência média

## Endpoints principais
| Método | Rota | Auth | Descrição |
|---|---|---|---|
| POST | `/auth/register` | não | Cria usuário |
| POST | `/auth/login` | não | Retorna JWT |
| POST | `/servicos` | sim | Cadastra serviço |
| GET | `/servicos` | sim | Lista serviços |
| GET | `/servicos/{id}` | sim | Detalhe |
| POST | `/servicos/{id}/checar` | sim | Executa check HTTP real |
| GET | `/servicos/{id}/checks` | sim | Histórico |
| GET | `/servicos/{id}/resumo` | sim | Disponibilidade/latência |

## Como rodar
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Docs: http://localhost:8000/docs (use o botão Authorize com o token Bearer).

## Testes
```bash
pytest -q
```

## Estrutura
```text
app/
  main.py, database.py, security.py
  models/ (usuario.py, servico.py, check.py)
  schemas/ (...)
  routers/ (auth.py, servicos.py)
  services/ (monitor_service.py)
.github/workflows/ci.yml
```
