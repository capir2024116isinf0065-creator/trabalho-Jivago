from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

import models
from database import Base, engine, SessionLocal
from sqlalchemy.orm import joinedload


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    if db.query(models.Plataforma).count() == 0:
        plataformas = [
            models.Plataforma(nome="PC"),
            models.Plataforma(nome="PlayStation 5"),
            models.Plataforma(nome="Xbox Series X"),
            models.Plataforma(nome="Nintendo Switch")
        ]

        db.add_all(plataformas)
        db.commit()

    db.close()

    yield


app = FastAPI(lifespan=lifespan)

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


# Página inicial
@app.get("/")
def listar(request: Request):
    db = SessionLocal()

    jogos = db.query(models.Jogo).options(joinedload(models.Jogo.plataforma)).all()

    db.close()

    return templates.TemplateResponse(
    request=request,
    name="lista.html",
    context={
        "jogos": jogos
    }
)


# Formulário
@app.get("/novo")
def novo(request: Request):
    db = SessionLocal()

    plataformas = db.query(models.Plataforma).all()

    db.close()

    return templates.TemplateResponse(
        request=request,
        name="form.html",
        context={
            "jogo": None,
            "plataformas": plataformas
        }
    )


# Cadastrar
@app.post("/novo")
def cadastrar(
    titulo: str = Form(...),
    desenvolvedora: str = Form(...),
    ano: int = Form(...),
    genero: str = Form(...),
    nota: float = Form(...),
    plataforma_id: int = Form(...)
):
    db = SessionLocal()

    jogo = models.Jogo(
        titulo=titulo,
        desenvolvedora=desenvolvedora,
        ano=ano,
        genero=genero,
        nota=nota,
        plataforma_id=plataforma_id
    )

    db.add(jogo)
    db.commit()

    db.close()

    return RedirectResponse("/", status_code=303)


# Editar
@app.get("/editar/{id}")
def editar(id: int, request: Request):
    db = SessionLocal()

    jogo = db.query(models.Jogo).filter(models.Jogo.id == id).first()
    plataformas = db.query(models.Plataforma).all()

    db.close()

    return templates.TemplateResponse(
        request=request,
        name="form.html",
        context={
            "jogo": jogo,
            "plataformas": plataformas
        }
    )


@app.post("/editar/{id}")
def atualizar(
    id: int,
    titulo: str = Form(...),
    desenvolvedora: str = Form(...),
    ano: int = Form(...),
    genero: str = Form(...),
    nota: float = Form(...),
    plataforma_id: int = Form(...)
):
    db = SessionLocal()

    jogo = db.query(models.Jogo).filter(models.Jogo.id == id).first()

    jogo.titulo = titulo
    jogo.desenvolvedora = desenvolvedora
    jogo.ano = ano
    jogo.genero = genero
    jogo.nota = nota
    jogo.plataforma_id = plataforma_id

    db.commit()

    db.close()

    return RedirectResponse("/", status_code=303)


# Excluir
@app.get("/excluir/{id}")
def excluir(id: int):
    db = SessionLocal()

    jogo = db.query(models.Jogo).filter(models.Jogo.id == id).first()

    if jogo:
        db.delete(jogo)
        db.commit()

    db.close()

    return RedirectResponse("/", status_code=303)