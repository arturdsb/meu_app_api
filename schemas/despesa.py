from sqlalchemy import DateTime
from pydantic import BaseModel, field_validator
from typing import Optional, List
from model.despesa import Despesa
from datetime import datetime, date


class DespesaSchema(BaseModel):
    """ Define como uma nova despesa a ser inserida deve ser representada
    """
    nome: str = "Aluguel"
    data_despesa: date = date(2023,10,25)
    valor: float = 1150.00

    @field_validator("data_despesa", mode="before")
    def parse_data(cls, value):
        if isinstance(value, str):
            try:
                return datetime.strptime(value, "%d/%m/%Y")    
            except:
                return datetime.fromisoformat(value)
        return value


class DespesaBuscaSchema(BaseModel):
    """ Define como deve ser a estrutura que representa a busca. Que será
        feita apenas com base no nome da despesa.
    """
    nome: str = "Teste"


class ListagemDespesasSchema(BaseModel):
    """ Define como uma listagem de despesas será retornada.
    """
    despesas:List[DespesaSchema]
    total: str


def apresenta_despesas(despesas: List[Despesa]):
    """ Retorna uma representação da despesa seguindo o schema definido em
        DespesaViewSchema.
    """
    result = []
    total = 0
    for despesa in despesas:
        valor = despesa.valor if despesa.valor else 0
        total += valor
        result.append({
            "nome": despesa.nome,
            "data_despesa": despesa.data_despesa.strftime("%d/%m/%Y") if despesa.data_despesa else "",
            "valor": f"R$ {despesa.valor:,.2f}".replace(",","x").replace(".", ",").replace("x","."),
        })
    total_formatado = f"R$ {total:,.2f}".replace(",","x").replace(".", ",").replace("x",".")

    return {
        "despesas": result,
        "total": total_formatado
    }


class DespesaViewSchema(BaseModel):
    """ Define como uma despesa será retornada: despesa + comentários.
    """
    id: int = 1
    nome: str = "Aluguel"
    data_despesa: str
    valor: float = 1150
    

class DespesaDelSchema(BaseModel):
    """ Define como deve ser a estrutura do dado retornado após uma requisição
        de remoção.
    """
    message: str
    nome: str

def apresenta_despesa(despesa: Despesa):
    """ Retorna uma representação da despesa seguindo o schema definido em
        DespesaViewSchema.
    """
    return {
        "id": despesa.id,
        "nome": despesa.nome,
        "data_despesa": despesa.data_despesa.strftime("%d/%m/%Y") if despesa.data_despesa else "",
        "valor": f"R$ {despesa.valor:,.2f}".replace(",","x").replace(".",",").replace("x","." \
        ""),
    }
