import pytest

from src.models import Category, LawnGrass, Order, Product, Smartphone, ZeroQuantityError

ERROR_MESSAGE = "Товар с нулевым количеством не может быть добавлен"
SUCCESS_MESSAGE = "Товар добавлен"
FINISH_MESSAGE = "Обработка добавления товара завершена"


@pytest.mark.parametrize(
    "product_class, extra_args",
    [
        (Product, ()),
        (Smartphone, (95.5, "S23", 256, "Серый")),
        (LawnGrass, ("Россия", "7 дней", "Зеленый")),
    ],
)
def test_zero_quantity_product(product_class, extra_args, capsys):
    """Проверяет запрет создания товара и его наследников с нулём."""
    with pytest.raises(ValueError, match=ERROR_MESSAGE):
        product_class("Товар", "Описание", 100.0, 0, *extra_args)

    assert capsys.readouterr().out == ""


def test_middle_price():
    """Средняя цена не зависит от остатков товаров."""
    first = Product("Первый", "Описание", 100.0, 1)
    second = Product("Второй", "Описание", 300.0, 10)
    category = Category("Категория", "Описание", [first, second])

    assert category.middle_price() == 200.0

    third = Product("Третий", "Описание", 500.0, 3)
    category.add_product(third)
    assert category.middle_price() == 300.0


def test_middle_price_empty_category():
    """Пустая категория возвращает ноль."""
    category = Category("Пустая", "Описание", [])
    assert category.middle_price() == 0


def test_middle_price_one_product():
    product = Product("Товар", "Описание", 123.45, 10)
    category = Category("Категория", "Описание", [product])
    assert category.middle_price() == 123.45


def test_zero_quantity_category(capsys):
    """Товар, остаток которого стал нулевым, не добавляется."""
    product = Product("Товар", "Описание", 100.0, 1)
    product.quantity = 0
    category = Category("Категория", "Описание", [])
    count_before = Category.product_count
    capsys.readouterr()

    with pytest.raises(ZeroQuantityError, match=ERROR_MESSAGE):
        category.add_product(product)

    assert category.get_products() == []
    assert Category.product_count == count_before
    assert capsys.readouterr().out.splitlines() == [ERROR_MESSAGE, FINISH_MESSAGE]


def test_successful_category_addition(capsys):
    product = Product("Товар", "Описание", 100.0, 1)
    category = Category("Категория", "Описание", [])
    capsys.readouterr()

    category.add_product(product)

    assert category.get_products() == [product]
    assert capsys.readouterr().out.splitlines() == [SUCCESS_MESSAGE, FINISH_MESSAGE]


@pytest.mark.parametrize("stock, requested", [(0, 1), (2, 0)])
def test_zero_quantity_order(stock, requested, capsys):
    product = Product("Товар", "Описание", 100.0, 2)
    product.quantity = stock
    capsys.readouterr()

    with pytest.raises(ZeroQuantityError, match=ERROR_MESSAGE):
        Order(product, requested)

    assert capsys.readouterr().out.splitlines() == [ERROR_MESSAGE, FINISH_MESSAGE]


def test_successful_order(capsys):
    product = Product("Товар", "Описание", 100.0, 2)
    capsys.readouterr()

    order = Order(product, 1)

    assert order.total_cost == 100.0
    assert capsys.readouterr().out.splitlines() == [SUCCESS_MESSAGE, FINISH_MESSAGE]


def test_category_invalid_type_finally(capsys):
    category = Category("Категория", "Описание", [])

    with pytest.raises(TypeError):
        category.add_product(None)

    assert capsys.readouterr().out.splitlines() == [FINISH_MESSAGE]


def test_order_invalid_quantity_finally(capsys):
    product = Product("Товар", "Описание", 100.0, 2)
    capsys.readouterr()

    with pytest.raises(ValueError):
        Order(product, -1)

    assert capsys.readouterr().out.splitlines() == [FINISH_MESSAGE]
