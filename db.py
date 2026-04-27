import os
from typing import Optional

from dotenv import load_dotenv
from sqlmodel import SQLModel, Field, Relationship, create_engine, Session

load_dotenv()


class OrderItem(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    product: str
    price: float
    quantity: int
    order_id: Optional[int] = Field(default=None, foreign_key="order.id")
    order: Optional["Order"] = Relationship(back_populates="items")


class Order(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    date: str  # formato DD/MM/AAAA
    customer: str
    payment_method: str  # "Pix", "Boleto", etc.
    items: list[OrderItem] = Relationship(back_populates="order")


DATABASE_URL = os.environ["DATABASE_URL"]

engine = create_engine(DATABASE_URL)


def create_db():
    SQLModel.metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session
