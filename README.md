# API Smart Savings

A API Smart Savings, criada para auxiliar no controle orçamentário dos usuários, executa a criação de despesas à base de dados através do método POST, também possibilita a busca das despesas pelo nome através do método GET, lista todas as despesas cadastradas e retorna o total pelo método GET e é possível realizar a remoção das despesas pelo nome através do método DELETE.

Bibliotecas utilizadas:
SQLalchemy: Permite trabalhar com banco de dados usando o Python
sqlachemy-utills: Utilidades extras para banco
Flask: Criar APIs e aplicações web
flask_openapi3: Criar APIs com documentação automática
flask_cors: Permite que o front-end acesse a API
os: Manipular arquivos e diretórios
datetime: Trabalhar com datas e horários
typing: Tipagem de dados
unicodedata: Manipular caracteres Unicode


---
## Como executar 


Será necessário ter todas as libs python listadas no `requirements.txt` instaladas.
Após clonar o repositório, é necessário ir ao diretório raiz, pelo terminal, para poder executar os comandos descritos abaixo.

> É fortemente indicado o uso de ambientes virtuais do tipo [virtualenv](https://virtualenv.pypa.io/en/latest/installation.html).

```
(env)$ pip install -r requirements.txt
```

Este comando instala as dependências/bibliotecas, descritas no arquivo `requirements.txt`.

Para executar a API  basta executar:

```
(env)$ flask run --host 0.0.0.0 --port 5000
```

Em modo de desenvolvimento é recomendado executar utilizando o parâmetro reload, que reiniciará o servidor
automaticamente após uma mudança no código fonte. 

```
(env)$ flask run --host 0.0.0.0 --port 5000 --reload
```

Abra o [http://localhost:5000/#/](http://localhost:5000/#/) no navegador para verificar o status da API em execução.
