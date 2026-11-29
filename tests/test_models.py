
from unittest.mock import patch

import pytest

from src.models import Category, CategoryIterator, LawnGrass, Product, Smartphone


def test_product_initialization():
    """Тест инициализации Product и геттера цены."""
    product = Product("Samsung", "256GB", 180000.0, 5)
    assert product.name == "Samsung"
    assert product.description == "256GB"
    assert product.price == 180000.0
    assert product.quantity == 5


def test_price_setter_valid():
    """Тест сеттера цены (корректное значение)."""
    product = Product("Samsung", "256GB", 180000.0, 5)
    product.price = 200000.0
    assert product.price == 200000.0


def test_price_setter_invalid(capsys):
    """Тест сеттера цены (некорректное значение)."""
    product = Product("Samsung", "256GB", 180000.0, 5)
    product.price = -100.0
    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out
    assert product.price == 180000.0


@patch("builtins.input", side_effect=["n"])
def test_price_setter_decrease_cancel(mock_input):
    """Тест отмены понижения цены."""
    product = Product("Samsung", "256GB", 180000.0, 5)
    product.price = 150000.0
    assert product.price == 180000.0


@patch("builtins.input", side_effect=["y"])
def test_price_setter_decrease_confirm(mock_input):
    """Тест подтверждения понижения цены."""
    product = Product("Samsung", "256GB", 180000.0, 5)
    product.price = 150000.0
    assert product.price == 150000.0


def test_category_initialization(sample_category):
    """Тест инициализации Category и геттера products."""
    assert sample_category.name == "Смартфоны"
    assert "Iphone 15, 210000.0 руб. Остаток: 8 шт." in sample_category.products


def test_add_product():
    """Тест добавления товара через метод add_product."""
    Category.product_count = 0

    category = Category("Пустая", "Описание", [])
    assert Category.product_count == 0

    product = Product("Телефон", "Хороший", 10000.0, 2)
    category.add_product(product)

    assert "Телефон, 10000.0 руб. Остаток: 2 шт." in category.products
    assert Category.product_count == 1


def test_new_product_classmethod():
    """Тест класс-метода new_product."""
    data = {
        "name": "Ноутбук",
        "description": "Мощный",
        "price": 50000.0,
        "quantity": 3,
    }
    product = Product.new_product(data)
    assert product.name == "Ноутбук"
    assert product.price == 50000.0


def test_new_product_duplicate_bonus():
    """Тест объединения дубликатов (дополнительное задание)."""
    existing_prod = Product("Ноутбук", "Мощный", 50000.0, 3)
    existing_list = [existing_prod]
    data = {
        "name": "Ноутбук",
        "description": "Мощный",
        "price": 55000.0,
        "quantity": 2,
    }
    product = Product.new_product(data, existing_list)

    assert product.quantity == 5
    assert product.price == 55000.0


def test_product_str():
    """Проверяет строковое представление товара."""
    product = Product("Телефон", "Смартфон", 80000, 5)
    expected = "Телефон, 80000 руб. Остаток: 5 шт."
    assert str(product) == expected


def test_category_str():
    """Проверяет строковое представление категории."""
    product1 = Product("Samsung", "Смартфон", 180000, 5)
    product2 = Product("iPhone", "Смартфон", 210000, 8)

    category = Category(
        "Смартфоны",
        "Мобильные телефоны",
        [product1, product2],
    )

    expected = "Смартфоны, количество продуктов: 13 шт."
    assert str(category) == expected


def test_product_add():
    """Проверяет сложение стоимости двух товаров."""
    product1 = Product("Телефон", "Смартфон", 100, 10)
    product2 = Product("Планшет", "Планшет", 200, 2)

    expected = 1400
    assert product1 + product2 == expected


def test_category_iterator():
    """Проверяет перебор товаров категории."""
    product1 = Product("Samsung", "Смартфон", 180000, 5)
    product2 = Product("iPhone", "Смартфон", 210000, 8)

    category = Category(
        "Смартфоны",
        "Мобильные телефоны",
        [product1, product2],
    )
    iterator = CategoryIterator(category)
    products = list(iterator)

    assert products == [product1, product2]


def test_category_iterator_stop_iteration():
    """Проверяет завершение перебора товаров."""
    product = Product("Samsung", "Смартфон", 180000, 5)

    category = Category(
        "Смартфоны",
        "Мобильные телефоны",
        [product],
    )
    iterator = CategoryIterator(category)

    assert next(iterator) is product
    with pytest.raises(StopIteration):
        next(iterator)


def test_smartphone_initialization():
    """Проверяет наследование и дополнительные атрибуты смартфона."""
    smartphone = Smartphone(
        "Samsung Galaxy S23 Ultra", "256GB", 180000.0, 5,
        95.5, "S23 Ultra", 256, "Серый",
    )

    assert isinstance(smartphone, Product)
    assert smartphone.name == "Samsung Galaxy S23 Ultra"
    assert smartphone.description == "256GB"
    assert smartphone.price == 180000.0
    assert smartphone.quantity == 5
    assert smartphone.efficiency == 95.5
    assert smartphone.model == "S23 Ultra"
    assert smartphone.memory == 256
    assert smartphone.color == "Серый"


def test_lawn_grass_initialization():
    """Проверяет наследование и дополнительные атрибуты газонной травы."""
    grass = LawnGrass(
        "Газонная трава", "Элитная трава", 500.0, 20,
        "Россия", "7 дней", "Зеленый",
    )

    assert isinstance(grass, Product)
    assert grass.name == "Газонная трава"
    assert grass.description == "Элитная трава"
    assert grass.price == 500.0
    assert grass.quantity == 20
    assert grass.country == "Россия"
    assert grass.germination_period == "7 дней"
    assert grass.color == "Зеленый"


def test_smartphone_add():
    """Разрешает складывать смартфоны между собой."""
    first = Smartphone("Samsung", "Смартфон", 100000, 5, 95.5, "S23", 256, "Серый")
    second = Smartphone("iPhone", "Смартфон", 200000, 3, 98.2, "15", 512, "Черный")

    assert first + second == 1100000


def test_lawn_grass_add():
    """Разрешает складывать газонную траву между собой."""
    first = LawnGrass("Трава 1", "Газон", 500, 20, "Россия", "7 дней", "Зеленый")
    second = LawnGrass("Трава 2", "Газон", 450, 15, "США", "5 дней", "Темно-зеленый")

    assert first + second == 16750


def test_add_different_classes_raises_type_error():
    """Запрещает сложение объектов разных классов, даже с Product."""
    smartphone = Smartphone("Samsung", "Смартфон", 100000, 5, 95.5, "S23", 256, "Серый")
    grass = LawnGrass("Трава", "Газон", 500, 20, "Россия", "7 дней", "Зеленый")
    product = Product("Ноутбук", "Компьютер", 50000, 2)

    with pytest.raises(TypeError):
        smartphone + grass
    with pytest.raises(TypeError):
        grass + smartphone
    with pytest.raises(TypeError):
        product + smartphone
    with pytest.raises(TypeError):
        smartphone + product


def test_add_product_accepts_subclasses():
    """Разрешает добавлять Product и оба его наследника."""
    category = Category("Товары", "Разные товары", [])
    product = Product("Ноутбук", "Компьютер", 50000, 2)
    smartphone = Smartphone("Samsung", "Смартфон", 100000, 5, 95.5, "S23", 256, "Серый")
    grass = LawnGrass("Трава", "Газон", 500, 20, "Россия", "7 дней", "Зеленый")

    category.add_product(product)
    category.add_product(smartphone)
    category.add_product(grass)

    assert category.get_products() == [product, smartphone, grass]


@pytest.mark.parametrize("invalid_product", ["Not a product", 123, None, []])
def test_add_product_rejects_other_types(invalid_product):
    """Не позволяет добавить в категорию объект, не являющийся товаром."""
    category = Category("Смартфоны", "Описание", [])
    count_before = Category.product_count

    with pytest.raises(TypeError):
        category.add_product(invalid_product)

    assert category.get_products() == []
    assert Category.product_count == count_before
