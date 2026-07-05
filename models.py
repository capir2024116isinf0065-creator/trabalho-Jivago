from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base


class Plataforma(Base):
    __tablename__ = "plataformas"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str]

    jogos = relationship(
        "Jogo",
        back_populates="plataforma"
    )


class Jogo(Base):
    __tablename__ = "jogos"

    id: Mapped[int] = mapped_column(primary_key=True)

    titulo: Mapped[str]
    desenvolvedora: Mapped[str]
    ano: Mapped[int]
    genero: Mapped[str]
    nota: Mapped[float]

    plataforma_id: Mapped[int] = mapped_column(
        ForeignKey("plataformas.id")
    )

    plataforma = relationship(
        "Plataforma",
        back_populates="jogos"
    )