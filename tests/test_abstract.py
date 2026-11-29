
import inspect

import pytest

from src.models import BaseProduct, LawnGrass, Product, Smartphone


def test_base_product_is_abstract():
    """Проверяет, что BaseProduct является абстрактным классом."""
    assert inspect.isabstract(BaseProduct)

    with pytest.raises(TypeError, match="abstract"):
        BaseProduct()


def test_base_product_abstract_methods():
    """Проверяет наличие обязательных абстрактных методов."""
    assert "__str__" in BaseProduct.__abstractmethods__
    assert "__add__" in BaseProduct.__abstractmethods__


def test_product_inherits_base_product():
    """Проверяет наследование и реализацию абстрактных методов."""
    assert issubclass(Product, BaseProduct)
    assert not inspect.isabstract(Product)

    product1 = Product("Телефон", "Смартфон", 100, 2)
    product2 = Product("Планшет", "Устройство", 200, 3)

    assert isinstance(product1, BaseProduct)
    assert str(product1) == "Телефон, 100 руб. Остаток: 2 шт."
    assert product1 + product2 == 800


def test_smartphone_inheritance():
    """Проверяет прямое наследование Smartphone от Product."""
    assert Smartphone.__bases__ == (Product,)
    assert issubclass(Smartphone, BaseProduct)


def test_lawn_grass_inheritance():
    """Проверяет прямое наследование LawnGrass от Product."""
    assert LawnGrass.__bases__ == (Product,)
    assert issubclass(LawnGrass, BaseProduct)
