import json
import os
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from product_tree import ProductBST
from order_list import OrderLinkedList

app = FastAPI(title="Tienda_Online")

product_tree = ProductBST()
order_list = OrderLinkedList()


class ProductCreate(BaseModel):
    product_id: int = Field(..., gt=0)
    name: str = Field(..., min_length=1)
    price: float = Field(..., gt=0)
    stock: int = Field(default=0, ge=0)


class OrderItemInput(BaseModel):
    product_id: int = Field(..., gt=0)
    quantity: int = Field(..., gt=0)


class OrderCreate(BaseModel):
    order_id: int = Field(..., gt=0)
    customer: str = Field(..., min_length=1)
    items: list[OrderItemInput] = Field(..., min_length=1)


class OrderUpdate(BaseModel):
    customer: str | None = Field(default=None, min_length=1)
    status: str | None = Field(default=None, min_length=1)
    items: list[OrderItemInput] | None = Field(default=None, min_length=1)


def _build_order_items(raw_items: list[OrderItemInput]) -> tuple[list[dict], float]:
    built_items = []
    total = 0.0

    for item in raw_items:
        product = product_tree.search(item.product_id)
        if product is None:
            raise HTTPException(
                status_code=404,
                detail=f"Product with id {item.product_id} not found in BST",
            )

        subtotal = round(product["price"] * item.quantity, 2)
        total = round(total + subtotal, 2)
        built_items.append(
            {
                "product_id": product["product_id"],
                "name": product["name"],
                "unit_price": product["price"],
                "quantity": item.quantity,
                "subtotal": subtotal,
            }
        )

    return built_items, total


@app.get("/")
def root():
    return {"message": "API Tienda Online activa (BST + Linked List)"}


@app.post("/products")
def create_product(data: ProductCreate):
    ok, msg = product_tree.insert(data.product_id, data.name, data.price, data.stock)
    if not ok:
        raise HTTPException(status_code=400, detail=msg)

    product = product_tree.search(data.product_id)
    # Serialización explícita a string JSON y deserialización de ejemplo
    serialized_product = json.dumps(product)
    deserialized_product = json.loads(serialized_product)

    return JSONResponse(
        content={
            "message": msg,
            "product": deserialized_product,
            "json_serialized": serialized_product,
        },
        status_code=201,
    )


@app.get("/products/{product_id}")
def get_product(product_id: int):
    product = product_tree.search(product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    serialized = json.dumps(product)
    return JSONResponse(content=json.loads(serialized), status_code=200)


@app.post("/orders")
def create_order(data: OrderCreate):
    items_built, total = _build_order_items(data.items)

    order_payload = {
        "order_id": data.order_id,
        "customer": data.customer,
        "items": items_built,
        "total": total,
        "status": "created",
    }

    # Serializar a JSON y deserializar antes de guardar en el nodo de la lista enlazada
    order_json_str = json.dumps(order_payload)
    order_data = json.loads(order_json_str)

    ok, msg = order_list.append(
        order_id=order_data["order_id"],
        customer=order_data["customer"],
        items=order_data["items"],
        total=order_data["total"],
        status=order_data["status"],
    )
    if not ok:
        raise HTTPException(status_code=400, detail=msg)

    return JSONResponse(
        content={
            "message": msg,
            "order": order_data,
            "serialized_json": order_json_str,
        },
        status_code=201,
    )


@app.get("/orders/{order_id}")
def get_order(order_id: int):
    order = order_list.get_by_id(order_id)
    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")

    serialized = json.dumps(order)
    return JSONResponse(content=json.loads(serialized), status_code=200)


@app.put("/orders/{order_id}")
def update_order(order_id: int, data: OrderUpdate):
    existing = order_list.get_by_id(order_id)
    if existing is None:
        raise HTTPException(status_code=404, detail="Order not found")

    new_items = None
    new_total = None
    if data.items is not None:
        new_items, new_total = _build_order_items(data.items)

    update_payload = {
        "customer": data.customer,
        "status": data.status,
        "items": new_items,
        "total": new_total,
    }
    update_json = json.dumps(update_payload)
    parsed_update = json.loads(update_json)

    updated = order_list.update(
        order_id=order_id,
        customer=parsed_update["customer"],
        items=parsed_update["items"],
        total=parsed_update["total"],
        status=parsed_update["status"],
    )

    return JSONResponse(
        content={"message": "Order updated successfully", "order": updated},
        status_code=200,
    )


@app.delete("/orders/{order_id}")
def delete_order(order_id: int):
    deleted = order_list.delete(order_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Order not found")

    return JSONResponse(
        content={"message": "Order deleted successfully", "order_id": order_id},
        status_code=200,
    )


@app.get("/orders")
def list_orders():
    orders = order_list.get_all()
    serialized_orders = json.dumps(orders)
    return JSONResponse(content=json.loads(serialized_orders), status_code=200)