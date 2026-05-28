from datetime import datetime, timezone
from decimal import Decimal
from typing import Literal
from uuid import UUID, uuid4

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI(title="Order Service", version="0.1.0")


class OrderCreateRequest(BaseModel):
    user_id: UUID
    amount: Decimal
    status: Literal["pending", "confirmed", "cancelled"] = "pending"


class OrderResponse(OrderCreateRequest):
    id: UUID
    created_at: datetime


orders: dict[UUID, OrderResponse] = {}


@app.get("/healthz")
def healthz() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/orders", response_model=OrderResponse, status_code=status.HTTP_201_CREATED)
def create_order(payload: OrderCreateRequest) -> OrderResponse:
    order = OrderResponse(id=uuid4(), created_at=datetime.now(timezone.utc), **payload.model_dump())
    orders[order.id] = order
    return order


@app.get("/orders", response_model=list[OrderResponse])
def list_orders() -> list[OrderResponse]:
    return list(orders.values())


@app.get("/orders/{order_id}", response_model=OrderResponse)
def get_order(order_id: UUID) -> OrderResponse:
    order = orders.get(order_id)
    if order is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order not found")
    return order


@app.put("/orders/{order_id}", response_model=OrderResponse)
def update_order(order_id: UUID, payload: OrderCreateRequest) -> OrderResponse:
    if order_id not in orders:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order not found")
    order = OrderResponse(id=order_id, created_at=orders[order_id].created_at, **payload.model_dump())
    orders[order_id] = order
    return order
