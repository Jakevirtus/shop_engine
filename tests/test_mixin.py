
from src.models import (
    BaseProduct,
    CreationLogMixin,
    LawnGrass,
    Product,
    Smartphone,
)


def test_product_creation_log(capsys):
    """Проверяет вывод информации при создании Product."""
    product = Product(
        "Продукт1",
        "Описание продукта",
        1200,
        10,
    )

    captured = capsys.readouterr()

    expected = (
        "Product('Продукт1', 'Описание продукта', "
        "1200, 10)"
    )

    assert captured.out.strip() == expected
    assert repr(product) == expected


def test_smartphone_creation_log(capsys):
    """Проверяет вывод всех параметров смартфона."""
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

    captured = capsys.readouterr()

    expected = (
        "Smartphone('Samsung', '256GB', 180000.0, "
        "5, 95.5, 'S23', 256, 'Серый')"
    )

    assert captured.out.strip() == expected
    assert repr(smartphone) == expected


def test_lawn_grass_creation_log(capsys):
    """Проверяет вывод всех параметров газонной травы."""
    grass = LawnGrass(
        "Газонная трава",
        "Для газона",
        500.0,
        20,
        "Россия",
        "7 дней",
        "Зеленый",
    )

    captured = capsys.readouterr()

    expected = (
        "LawnGrass('Газонная трава', 'Для газона', "
        "500.0, 20, 'Россия', '7 дней', 'Зеленый')"
    )

    assert captured.out.strip() == expected
    assert repr(grass) == expected


def test_mixin_inheritance():
    """Проверяет включение миксина в цепочку наследования."""
    assert Product.__bases__ == (
        CreationLogMixin,
        BaseProduct,
    )

    assert issubclass(Product, CreationLogMixin)
    assert issubclass(Smartphone, CreationLogMixin)
    assert issubclass(LawnGrass, CreationLogMixin)


def test_creation_log_printed_once(capsys):
    """Проверяет, что сообщение выводится один раз."""
    product = Product(
        "Товар",
        "Описание",
        1000,
        5,
    )

    captured = capsys.readouterr()

    expected = "Product('Товар', 'Описание', 1000, 5)\n"

    assert captured.out == expected

    repr(product)

    captured = capsys.readouterr()

    assert captured.out == ""
