from sqlalchemy.exc import IntegrityError
from app.models import Product
from datetime import datetime

class ProductAlreadyExists(Exception):
    pass

def create_product(db, data):
    try:
        product = Product(**data)
        db.add(product)
        db.commit()
        db.refresh(product)
        return product
    except IntegrityError:
        db.rollback()
        raise ProductAlreadyExists("Produto com esse nome já existe.")
