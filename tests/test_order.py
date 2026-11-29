
import inspect

import pytest

from src.models import (
    BaseProductStorage,
    Category,
    Order,
    Product,
    Smartphone,
)


def test_base_product_storage_is_abstract():
    """Проверяет абстрактность общего базового класса."""
    assert inspect.isabstract(BaseProductStorage)

    assert "total_quantity" in BaseProductStorage.__abstractmethods__
    assert "total_cost" in BaseProductStorage.__abstractmethods__

    with pytest.raises(TypeError):
        BaseProductStorage()


def test_order_and_category_inheritance():
    """Проверяет наследование от BaseProductStorage."""
    assert issubclass(Order, BaseProductStorage)
    assert issubclass(Category, BaseProductStorage)

    assert not inspect.isabstract(Order)
    assert not inspect.isabstract(Category)


def test_order_initialization():
    """Проверяет создание заказа и расчёт стоимости."""
    product = Product("Телефон", "Смартфон", 10000.0, 5)
    order = Order(product, 2)

    assert order.product is product
    assert order.quantity == 2
    assert order.total_quantity == 2
    assert order.total_cost == 20000.0


def test_order_str():
    """Проверяет строковое представление заказа."""
    product = Product("Ноутбук", "Компьютер", 50000.0, 3)
    order = Order(product, 2)

    expected = (
        "Заказ: Ноутбук, количество: 2 шт., "
        "стоимость: 100000.0 руб."
    )

    assert str(order) == expected


def test_order_accepts_product_subclass():
    """Проверяет возможность заказать смартфон."""
    smartphone = Smartphone(
        "Samsung",
        "256GB",
        180000.0,
        5,
        95.5,
        "S23",
        256,
        "Серый",
    )

    order = Order(smartphone, 3)

    assert order.product is smartphone
    assert order.total_quantity == 3
    assert order.total_cost == 540000.0


@pytest.mark.parametrize(
    "invalid_product",
    [None, "Телефон", 123],
)
def test_order_rejects_invalid_product(invalid_product):
    """Проверяет запрет создания заказа с посторонним объектом."""
    with pytest.raises(TypeError):
        Order(invalid_product, 2)


@pytest.mark.parametrize(
    "invalid_quantity",
    [0, -2, 1.5, "2", None, True, False],
)
def test_order_rejects_invalid_quantity(invalid_quantity):
    """Проверяет недопустимые значения количества."""
    product = Product("Телефон", "Смартфон", 10000.0, 5)

    with pytest.raises(ValueError):
        Order(product, invalid_quantity)


def test_order_total_cost_updates():
    """Проверяет пересчёт стоимости при изменении цены."""
    product = Product("Телефон", "Смартфон", 10000.0, 5)
    order = Order(product, 2)

    assert order.total_cost == 20000.0

    product.price = 12000.0

    assert order.total_cost == 24000.0


def test_category_total_quantity_and_cost():
    """Проверяет общие свойства категории."""
    product1 = Product("Телефон", "Смартфон", 100.0, 5)
    product2 = Product("Планшет", "Устройство", 200.0, 3)

    category = Category(
        "Электроника",
        "Различные устройства",
        [product1, product2],
    )

    assert category.total_quantity == 8
    assert category.total_cost == 1100.0

    product3 = Product("Наушники", "Аксессуар", 300.0, 2)
    category.add_product(product3)

    assert category.total_quantity == 10
    assert category.total_cost == 1700.0


def test_empty_category_totals():
    """Проверяет количество и стоимость пустой категории."""
    category = Category("Пустая", "Без товаров", [])

    assert category.total_quantity == 0
    assert category.total_cost == 0
