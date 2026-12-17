from typing import Literal, Optional

from pydantic import BaseModel, Field


class ProductBase(BaseModel):
    sku: str = Field(..., min_length=1, max_length=64, examples=["TSHIRT-BLK-M"])
    name: str = Field(..., min_length=1, max_length=200, examples=["Футболка чёрная, M"])
    price: float = Field(..., ge=0, examples=[4990])
    min_quantity: int = Field(0, ge=0, description="Минимальный остаток для уведомления")


class ProductCreate(ProductBase):
    quantity: int = Field(0, ge=0)


class ProductUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=200)
    price: Optional[float] = Field(None, ge=0)
    min_quantity: Optional[int] = Field(None, ge=0)


class Product(ProductBase):
    id: int
    quantity: int
    created_at: str
