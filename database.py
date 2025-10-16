from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = "sqlite:///./products.db"

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    price = Column(Float)
    description = Column(String, nullable=True)


Base.metadata.create_all(bind=engine)
def init_db():
    db = SessionLocal()
    if db.query(Product).count() == 0:
        products = [
            Product(id=1, name="Laptop", price=999.99, description="High-end gaming laptop"),
            Product(id=2, name="Wireless Mouse", price=29.99, description="Ergonomic wireless mouse"),
            Product(id=3, name="Keyboard", price=59.99, description=None)
        ]
        db.add_all(products)
        db.commit()
    db.close()
    
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
