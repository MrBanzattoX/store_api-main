import pytest
from store.usecases import create_product, ProductAlreadyExists
from store.models import Product

def test_create_product_success(db_session):
    data = {"name": "Smartphone", "price": 6000}
    product = create_product(db_session, data)
    assert product.name == "Smartphone"
    assert product.price == 6000

def test_create_product_duplicate(db_session):
    data = {"name": "Smartphone", "price": 6000}
    create_product(db_session, data)
    with pytest.raises(ProductAlreadyExists):
        create_product(db_session, data)
