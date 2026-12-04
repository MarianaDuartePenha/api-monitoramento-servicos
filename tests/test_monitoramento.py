import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from app.database import Base, get_db
from app.main import app


@pytest.fixture()
def client():
    engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
    Testing = sessionmaker(bind=engine, autoflush=False, autocommit=False)
    Base.metadata.create_all(bind=engine)

    def override():
        db = Testing()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()


def auth_header(client):
    client.post("/auth/register", json={"nome": "Mari", "email": "mari@exemplo.com", "senha": "segredo123"})
    r = client.post("/auth/login", data={"username": "mari@exemplo.com", "password": "segredo123"})
    assert r.status_code == 200
    token = r.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_auth_e_crud_servico(client):
    h = auth_header(client)
    r = client.post("/servicos", json={"nome": "Meu site", "url": "https://example.com"}, headers=h)
    assert r.status_code == 201
    servico = r.json()
    assert servico["nome"] == "Meu site"

    r = client.get("/servicos", headers=h)
    assert r.status_code == 200
    assert len(r.json()) == 1


def test_check_e_resumo(client, monkeypatch):
    h = auth_header(client)
    r = client.post("/servicos", json={"nome": "API", "url": "https://example.com"}, headers=h)
    sid = r.json()["id"]

    async def fake_executar_check(db, servico):
        from app.models.check import Check
        c = Check(servico_id=servico.id, status_code=200, ok=True, latencia_ms=42.0, erro=None)
        db.add(c); db.commit(); db.refresh(c)
        return c

    monkeypatch.setattr("app.routers.servicos.executar_check", fake_executar_check)

    r = client.post(f"/servicos/{sid}/checar", headers=h)
    assert r.status_code == 200
    assert r.json()["ok"] is True

    r = client.get(f"/servicos/{sid}/resumo", headers=h)
    assert r.status_code == 200
    resumo = r.json()
    assert resumo["total_checks"] == 1
    assert resumo["disponibilidade_pct"] == 100.0


def test_protegido_sem_token(client):
    r = client.get("/servicos")
    assert r.status_code == 401
