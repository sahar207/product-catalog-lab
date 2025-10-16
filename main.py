# main.py
from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List, Optional
from pydantic import BaseModel
from database import Product, get_db, init_db

# إنشاء التطبيق وتشغيل init_db() لإنشاء الجداول إذا لم تكن موجودة
app = FastAPI(title="Product Catalog API", description="A simple product catalog with FastAPI and SQLite")
init_db()

# Pydantic models
class ProductSchema(BaseModel):
    id: int
    name: str
    price: float
    description: Optional[str] = None

    class Config:
        orm_mode = True

class ProductCreate(BaseModel):
    name: str
    price: float
    description: Optional[str] = None

# Endpoints

# GET /products -> عرض جميع المنتجات
@app.get("/products", response_model=List[ProductSchema])
def read_products(db: Session = Depends(get_db)):
    return db.query(Product).all()

# GET /products/{product_id} -> عرض منتج واحد حسب ID
@app.get("/products/{product_id}", response_model=ProductSchema)
def read_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product
@app.post("/products", response_model=ProductSchema)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    db_product = Product(
        name=product.name,
        price=product.price,
        description=product.description
    )
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product
