from store.schemas import ProductSchema
from datetime import datetime

def test_product_schema_creation():
    data = {
        "name": "Notebook Gamer",
        "price": 7500,
        "updated_at": datetime.utcnow()
    }
    product = ProductSchema(**data)
    assert product.name == "Notebook Gamer"
    assert product.price == 7500
