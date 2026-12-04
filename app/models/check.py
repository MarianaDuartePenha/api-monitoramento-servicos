from datetime import datetime, timezone
from sqlalchemy import String, DateTime, ForeignKey, Integer, Float, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base


class Check(Base):
    __tablename__ = "checks"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    servico_id: Mapped[int] = mapped_column(ForeignKey("servicos.id"), nullable=False, index=True)
    status_code: Mapped[int | None] = mapped_column(Integer, nullable=True)
    ok: Mapped[bool] = mapped_column(Boolean, nullable=False)
    latencia_ms: Mapped[float | None] = mapped_column(Float, nullable=True)
    erro: Mapped[str | None] = mapped_column(String(300), nullable=True)
    criado_em: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    servico = relationship("Servico", back_populates="checks")

