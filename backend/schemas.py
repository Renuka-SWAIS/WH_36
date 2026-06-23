from pydantic import BaseModel, Field
from typing import Optional
from datetime import date


# ---------------- PRODUCT ----------------
class ProductCreate(BaseModel):
    sku_code: str
    product_name: str
    category: str
    weight: float = Field(gt=0)


class ProductUpdate(BaseModel):
    sku_code: Optional[str] = None
    product_name: Optional[str] = None
    category: Optional[str] = None
    weight: Optional[float] = Field(default=None, gt=0)


class ProductResponse(BaseModel):
    product_id: int
    sku_code: str
    product_name: str
    category: str
    weight: float

    model_config = {"from_attributes": True}


# ---------------- INVENTORY ----------------
class InventoryCreate(BaseModel):
    product_id: int
    location_id: int
    quantity: int = Field(gt=0)


class StockUpdate(BaseModel):
    quantity: int = Field(gt=0)


class InventoryResponse(BaseModel):
    inventory_id: int
    product_id: int
    location_id: int
    quantity: int

    model_config = {"from_attributes": True}


# ---------------- ORDER HISTORY ----------------
class OrderCreate(BaseModel):
    product_id: int
    quantity: int = Field(gt=0)


class OrderResponse(BaseModel):
    order_id: int
    product_id: int
    quantity: int
    order_date: date

    model_config = {"from_attributes": True}


# ---------------- FORECAST ----------------
class ForecastResponse(BaseModel):
    forecast_id: int
    product_id: int
    current_demand: int
    predicted_demand: int
    forecast_date: date

    model_config = {"from_attributes": True}