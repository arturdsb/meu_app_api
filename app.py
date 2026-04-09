from flask_openapi3 import OpenAPI, Info, Tag
from flask import redirect
from urllib.parse import unquote
from datetime import date

from sqlalchemy.exc import IntegrityError

from model import Session, Despesa
from model.despesa import normalizar_texto
from logger import logger
from schemas import *
from flask_cors import CORS

info = Info(title="Smart Savings API", version="1.0.0")
app = OpenAPI(__name__, info=info)
CORS(app)

# definindo tags
home_tag = Tag(name="Documentação", description="Seleção de documentação: Swagger, Redoc ou RapiDoc")
despesa_tag = Tag(name="Despesa", description="Adição, visualização e remoção de despesas à base")


@app.get('/', tags=[home_tag])
def home():
    """Redireciona para /openapi, tela que permite a escolha do estilo de documentação.
    """
    return redirect('/openapi')


@app.post('/despesa', tags=[despesa_tag],
            responses={"200": DespesaViewSchema, "409": ErrorSchema, "400": ErrorSchema})
def add_despesa(form: DespesaSchema):
    """Adiciona uma Despesa à base de dados

    Retorna uma representação das despesas e comentários associados.
    """

    data = form.data_despesa
    if isinstance(data, str):
        data = date.fromisoformat(data)

    session = Session()

    try:
        nome_normalizado = normalizar_texto(form.nome)


        existente = session.query(Despesa).filter_by(nome_normalizado=nome_normalizado, data_despesa=data).first()
        
        if existente:
            return {"message": "Já existe uma despesa com esse nome nesta data"}, 409
        
        despesa = Despesa(
            nome=form.nome,
            data_despesa=data,
            valor=form.valor
            )
    
        session.add(despesa)
        session.commit()

        return apresenta_despesa(despesa), 200

    except IntegrityError:
        session.rollback()
        return {"message": "Despesa duplicada"}, 409

    except Exception as e:
        session.rollback()
        logger.error(f"Erro ao adicionar despesa '{form.nome}': {str(e)} ")
        return {"message": "Erro interno ao salvar despesa"}, 500

    finally:
        session.close()
               

@app.get('/despesas', tags=[despesa_tag],
         responses={"200": ListagemDespesasSchema, "404": ErrorSchema})
def get_despesas():
    """Faz a busca por todas as despesas cadastradas
    
    
    Retorna uma representação da listagem de despesas.
    """
    logger.debug(f'Levantando despesas')
    session = Session()

    try:
        despesas = session.query(Despesa).all()
    
        if not despesas:
            return {"despesas": []}, 200
        else:
            logger.debug(f'{len(despesas)} despesas encontradas')
            print(despesas)
            return apresenta_despesas(despesas), 200
    finally:
        session.close()


@app.get('/despesa', tags=[despesa_tag],
         responses={"200": DespesaViewSchema, "404": ErrorSchema})
def get_despesa(query:DespesaBuscaSchema):
    """Faz a busca por uma Despesa a partir do nome da despesa
    
    Retorna uma representação dos produtos e comentários associados.
    """
    despesa_nome = query.nome
    nome_normalizado = normalizar_texto(despesa_nome)
    logger.debug(f' Coletando dados sobre despesa #{despesa_nome}')
    session = Session()
    try:
        despesa = session.query(Despesa).filter(Despesa.nome_normalizado.like(f"%{nome_normalizado}%")).first()
    
        if not despesa:
            return {"message": "Despesa não encontrada na base"}, 404
        
        logger.debug(f"Despesa encontrada: '{despesa.nome}'")
        return apresenta_despesa(despesa), 200
    
    finally:
        session.close()


@app.delete('/despesa', tags=[despesa_tag],
            responses={"200": DespesaDelSchema, "404": ErrorSchema})
def del_despesa(query: DespesaBuscaSchema):
    """Deleta uma despesa a partir do nome de despesa informada

    Retorna uma mensagem de confirmação de remoção.
    """
    despesa_nome = unquote(unquote(query.nome))
    nome_normalizado = normalizar_texto(despesa_nome)

    logger.debug(f"Deletando dados sobre despesa #{despesa_nome}")
    
    session = Session()
    try:
        despesas = session.query(Despesa).filter(Despesa.nome_normalizado.like(f"%{nome_normalizado}%")).all()

        if not despesas:
            error_msg = "Despesa não encontrada na base"
            logger.warning(f"Erro ao deletar despesa '{despesa_nome}', {error_msg}")
            return {"message": error_msg}, 404
        
        for despesa in despesas:
            session.delete(despesa)

        session.commit()

        logger.debug(f"{len(despesas)} despesas(s) deletadas(s)")
        return {
            "message": f"{len(despesas)} despesa(s) removida(s) ",
            "nome": despesa_nome
        }, 200
        
    finally:    
        session.close()