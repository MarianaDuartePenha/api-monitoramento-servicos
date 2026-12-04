import time
import httpx
from sqlalchemy.orm import Session
from app.models.check import Check
from app.models.servico import Servico


async def executar_check(db: Session, servico: Servico) -> Check:
    inicio = time.perf_counter()
    status_code = None
    ok = False
    erro = None
    try:
        async with httpx.AsyncClient(timeout=5.0, follow_redirects=True) as client:
            resp = await client.get(servico.url)
        status_code = resp.status_code
        ok = 200 <= resp.status_code < 400
    except Exception as exc:
        erro = str(exc)[:280]
        ok = False
    latencia = round((time.perf_counter() - inicio) * 1000, 2)

    check = Check(
        servico_id=servico.id,
        status_code=status_code,
        ok=ok,
        latencia_ms=latencia,
        erro=erro,
    )
    db.add(check)
    db.commit()
    db.refresh(check)
    return check


def resumo(db: Session, servico_id: int) -> dict:
    checks = db.query(Check).filter(Check.servico_id == servico_id).all()
    total = len(checks)
    oks = sum(1 for c in checks if c.ok)
    latencias = [c.latencia_ms for c in checks if c.latencia_ms is not None]
    return {
        "servico_id": servico_id,
        "total_checks": total,
        "checks_ok": oks,
        "disponibilidade_pct": round((oks / total) * 100, 2) if total else 0.0,
        "latencia_media_ms": round(sum(latencias) / len(latencias), 2) if latencias else None,
    }
