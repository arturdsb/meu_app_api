from sqlalchemy import Column, String, Integer, DateTime, Float, UniqueConstraint, Date
from datetime import datetime, date
from typing import Union

import unicodedata

from  model import Base


#Função de normalização de texto
def normalizar_texto(texto: str) -> str:
    texto = texto.lower().strip()
    texto = unicodedata.normalize('NFKD', texto)
    texto = ''.join(c for c in texto if not unicodedata.combining(c))
    return texto

class Despesa(Base):
    __tablename__ = 'despesa'

    id = Column("pk_despesa", Integer, primary_key=True)
    nome = Column(String(140))
    nome_normalizado = Column(String(140))
    valor = Column(Float)
    data_despesa = Column(Date)
    data_insercao = Column(DateTime, default=datetime.now)

    __table_args__ = (
        UniqueConstraint('nome_normalizado', 'data_despesa', name='uq_nome_data'),
    )

    def __init__(self, data_despesa:date, nome:str, valor:float,
                 data_insercao:Union[DateTime, None] = None):
        """
        Cria uma Despesa

        Arguments:
            nome: nome da despesa.
            data_despesa: data em que a despesa ocorreu
            valor: valor da despesa
            data_insercao: data de quando a despesa foi inserida na base
        """
        self.nome = nome
        self.nome_normalizado = normalizar_texto(nome)
        self.data_despesa = data_despesa
        self.valor = valor

        # se não for informada, será o data exata da inserção no banco
        if data_insercao:
            self.data_insercao = data_insercao


