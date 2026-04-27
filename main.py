from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import SQLModel, Session, select

from db import Order, OrderItem, create_db, get_session


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db()
    yield


app = FastAPI(title="Order API", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class OrderItemInput(SQLModel):
    product: str
    price: float
    quantity: int


class OrderInput(SQLModel):
    date: str
    customer: str
    payment_method: str
    items: list[OrderItemInput]


class OrderItemOutput(SQLModel):
    id: int
    product: str
    price: float
    quantity: int


class OrderOutput(SQLModel):
    id: int
    date: str
    customer: str
    payment_method: str
    items: list[OrderItemOutput]


@app.get("/orders", response_model=list[OrderOutput])
def list_orders(session: Session = Depends(get_session)):
    orders = session.exec(select(Order)).all()
    return orders


@app.get("/orders/{order_id}", response_model=OrderOutput)
def get_order(order_id: int, session: Session = Depends(get_session)):
    order = session.get(Order, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Pedido não encontrado")
    return order


@app.post("/orders", response_model=OrderOutput, status_code=201)
def create_order(data: OrderInput, session: Session = Depends(get_session)):
    order = Order(
        date=data.date, customer=data.customer, payment_method=data.payment_method
    )
    session.add(order)
    session.flush()

    for item_data in data.items:
        item = OrderItem(
            product=item_data.product,
            price=item_data.price,
            quantity=item_data.quantity,
            order_id=order.id,
        )
        session.add(item)

    session.commit()
    session.refresh(order)
    return order


@app.put("/orders/{order_id}", response_model=OrderOutput)
def update_order(
    order_id: int, data: OrderInput, session: Session = Depends(get_session)
):
    order = session.get(Order, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Pedido não encontrado")

    order.date = data.date
    order.customer = data.customer
    order.payment_method = data.payment_method

    for item in order.items:
        session.delete(item)
    session.flush()

    for item_data in data.items:
        item = OrderItem(
            product=item_data.product,
            price=item_data.price,
            quantity=item_data.quantity,
            order_id=order.id,
        )
        session.add(item)

    session.commit()
    session.refresh(order)
    return order


@app.post("/orders/{order_id}/item", response_model=OrderItemOutput, status_code=201)
def add_item(order_id: int, data: OrderItemInput, session: Session = Depends(get_session)):
    order = session.get(Order, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Pedido não encontrado")

    item = OrderItem(
        product=data.product,
        price=data.price,
        quantity=data.quantity,
        order_id=order_id,
    )
    session.add(item)
    session.commit()
    session.refresh(item)
    return item


@app.delete("/orders/{order_id}", status_code=204)
def delete_order(order_id: int, session: Session = Depends(get_session)):
    order = session.get(Order, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Pedido não encontrado")

    for item in order.items:
        session.delete(item)
    session.delete(order)
    session.commit()
