# mcp_server.py
import sys
from pathlib import Path
from typing import List

# إضافة مجلد المشروع لمسار بايثون
sys.path.append(str(Path(__file__).parent))

from fastmcp import FastMCP
from main import Product, get_db  # إذا كنت تحب تربط مع قاعدة البيانات
from sqlalchemy.orm import Session

# إنشاء MCP Server
mcp = FastMCP(
    name="Product Catalog MCP Server",
    host="localhost",
    port=8001  # منفذ مختلف عن FastAPI (8000)
)

# مثال على أداة تعرض كل المنتجات
@mcp.tool()
def list_products() -> List[dict]:
    """List all available products with their ID, name, price, and description."""
    db: Session = next(get_db())  # نستعمل get_db من main.py
    products = db.query(Product).all()
    return [  # نحول كل كائن إلى dict
        {
            "id": p.id,
            "name": p.name,
            "price": p.price,
            "description": p.description,
        }
        for p in products
    ]

# مثال على أداة تعرض منتج معين
@mcp.tool()
def get_product(product_id: int) -> dict:
    """Retrieve details of a specific product by its ID."""
    db: Session = next(get_db())
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        return {"error": "Product not found"}
    return {
        "id": product.id,
        "name": product.name,
        "price": product.price,
        "description": product.description,
    }

# تشغيل MCP Server
if __name__ == "__main__":
    mcp.run()
