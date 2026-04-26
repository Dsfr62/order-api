from typing import Optional
from sqlmodel import SQLModel, Field, Relationship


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
