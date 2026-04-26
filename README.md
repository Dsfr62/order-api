# order-api

Backend do Fast Order App — API REST construída com FastAPI, SQLModel e SQLite.

## Requisitos

- Python 3.11+
- [uv](https://docs.astral.sh/uv/) ou `pip`

## Instalação

```bash
# Criar e ativar virtualenv
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Instalar dependências
pip install -r requirements.txt
```

## Executar

```bash
uvicorn main:app --reload
```

A API estará disponível em `http://localhost:8000`.  
Documentação interativa: `http://localhost:8000/docs`.

## Endpoints

| Método | Rota            | Ação                        |
|--------|-----------------|-----------------------------|
| GET    | `/orders`       | Lista todos os pedidos      |
| POST   | `/orders`       | Cria um novo pedido         |
| GET    | `/orders/{id}`  | Retorna um pedido pelo ID   |
| PUT    | `/orders/{id}`  | Atualiza um pedido          |
| DELETE | `/orders/{id}`  | Remove um pedido            |

## Modelos

Definidos em [db.py](db.py) com **SQLModel** (SQLAlchemy + Pydantic).

```
Order
├── id            int (PK)
├── date          str  — formato DD/MM/AAAA
├── customer      str
├── payment_method str — ex: "Pix", "Boleto"
└── items         list[OrderItem]

OrderItem
├── id        int (PK)
├── product   str
├── price     float
├── quantity  int
└── order_id  int (FK → order.id)
```

## Migrações (Alembic)

```bash
# Gerar revisão após alterar os modelos
alembic revision --autogenerate -m "descrição"

# Aplicar migrações pendentes
alembic upgrade head

# Reverter a última migração
alembic downgrade -1
```

## Variáveis de ambiente

| Variável       | Padrão                  | Descrição              |
|----------------|-------------------------|------------------------|
| `DATABASE_URL` | `sqlite:///./orders.db` | URL de conexão ao banco|
