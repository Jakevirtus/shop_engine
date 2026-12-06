import json
from abc import ABC, abstractmethod
from typing import Any, Dict, List


class ZeroQuantityError(ValueError):
    """Ошибка добавления товара с нулевым количеством."""


class BaseProduct(ABC):
    """Абстрактный базовый класс для всех товаров."""

    @abstractmethod
    def __str__(self) -> str:
        """Возвращает строковое представление товара."""
        raise NotImplementedError

    @abstractmethod
    def __add__(self, other: "BaseProduct") -> float:
        """Возвращает общую стоимость товаров."""
        raise NotImplementedError


class CreationLogMixin:
    """Выводит информацию о созданном объекте."""

    def __init__(self) -> None:
        super().__init__()
        print(repr(self))

    def __repr__(self) -> str:
        """Возвращает название класса и параметры объекта."""
        arguments = [
            self.name,
            self.description,
            self.price,
            self.quantity,
        ]

        common_attributes = {
            "name",
            "description",
            "_Product__price",
            "quantity",
        }

        for attribute, value in vars(self).items():
            if attribute not in common_attributes:
                arguments.append(value)

        arguments_string = ", ".join(repr(arg) for arg in arguments)
        return f"{type(self).__name__}({arguments_string})"


class Product(CreationLogMixin, BaseProduct):
    """Класс для описания товара в магазине."""

    def __init__(
        self, name: str, description: str, price: float, quantity: int
    ):
        if quantity == 0:
            raise ValueError(
                "Товар с нулевым количеством не может быть добавлен"
            )

        self.name = name
        self.description = description
        self.__price = price
        self.quantity = quantity

        super().__init__()

    def __str__(self) -> str:
        """Возвращает строковое представление товара."""
        return (
            f"{self.name}, {self.price} руб. "
            f"Остаток: {self.quantity} шт."
        )

    def __add__(self, other: "Product") -> float:
        """Возвращает общую стоимость товаров одинакового класса."""
        if type(self) is not type(other):
            raise TypeError("Нельзя складывать товары разных классов")

        return (
            self.price * self.quantity
            + other.price * other.quantity
        )

    @property
    def price(self) -> float:
        """Геттер для получения цены."""
        return self.__price

    @price.setter
    def price(self, new_price: float) -> None:
        """Сеттер для установки цены с проверками."""
        if new_price <= 0:
            print("Цена не должна быть нулевая или отрицательная")
            return

        if new_price < self.__price:
            confirm = input(
                "Вы уверены, что хотите понизить цену? (y/n): "
            )
            if confirm.lower() != "y":
                return

        self.__price = new_price

    @classmethod
    def new_product(
        cls,
        product_data: Dict[str, Any],
        existing_products: List["Product"] = None,
    ) -> "Product":
        """Класс-метод для создания товара из словаря."""
        if existing_products:
            for prod in existing_products:
                if prod.name == product_data["name"]:
                    prod.quantity += product_data["quantity"]

                    if product_data["price"] > prod.price:
                        prod.price = product_data["price"]

                    return prod

        return cls(
            name=product_data["name"],
            description=product_data["description"],
            price=product_data["price"],
            quantity=product_data["quantity"],
        )


class Smartphone(Product):
    """Класс для описания смартфона."""

    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        efficiency: float,
        model: str,
        memory: int,
        color: str,
    ) -> None:
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color

        super().__init__(name, description, price, quantity)


class LawnGrass(Product):
    """Класс для описания газонной травы."""

    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        country: str,
        germination_period: str,
        color: str,
    ) -> None:
        self.country = country
        self.germination_period = germination_period
        self.color = color

        super().__init__(name, description, price, quantity)


class BaseProductStorage(ABC):
    """Общий абстрактный класс для категорий и заказов."""

    @property
    @abstractmethod
    def total_quantity(self) -> int:
        """Возвращает общее количество единиц товаров."""
        raise NotImplementedError

    @property
    @abstractmethod
    def total_cost(self) -> float:
        """Возвращает общую стоимость товаров."""
        raise NotImplementedError


class Category(BaseProductStorage):
    """Класс для описания категории товаров."""

    category_count = 0
    product_count = 0

    def __init__(
        self, name: str, description: str, products: List[Product]
    ):
        self.name = name
        self.description = description
        self.__products = products

        Category.category_count += 1
        Category.product_count += len(products)

    def __str__(self) -> str:
        """Возвращает строковое представление категории."""
        return (
            f"{self.name}, количество продуктов: "
            f"{self.total_quantity} шт."
        )

    @property
    def total_quantity(self) -> int:
        """Возвращает количество единиц товаров в категории."""
        return sum(product.quantity for product in self.__products)

    @property
    def total_cost(self) -> float:
        """Возвращает стоимость всех товаров в категории."""
        return sum(
            product.price * product.quantity
            for product in self.__products
        )

    def add_product(self, product: Product) -> None:
        """Добавляет в категорию только товары и их наследников."""
        try:
            if not isinstance(product, Product):
                raise TypeError(
                    "Можно добавлять только объекты класса Product"
                )
            if product.quantity == 0:
                raise ZeroQuantityError(
                    "Товар с нулевым количеством не может быть добавлен"
                )
            self.__products.append(product)
            Category.product_count += 1
        except ZeroQuantityError as error:
            print(error)
            raise
        else:
            print("Товар добавлен")
        finally:
            print("Обработка добавления товара завершена")

    def middle_price(self) -> float:
        """Возвращает среднюю цену товаров без учёта их количества."""
        try:
            return sum(product.price for product in self.__products) / len(
                self.__products
            )
        except ZeroDivisionError:
            return 0

    def get_products(self) -> List[Product]:
        """Возвращает копию списка товаров категории."""
        return self.__products.copy()

    @property
    def products(self) -> str:
        """Геттер, возвращающий строку со списком товаров."""
        result = ""

        for product in self.__products:
            result += f"{product}\n"

        return result


class Order(BaseProductStorage):
    """Класс заказа, содержащего один товар."""

    def __init__(self, product: Product, quantity: int) -> None:
        try:
            if not isinstance(product, Product):
                raise TypeError(
                    "В заказ можно добавить только объект Product"
                )

            if product.quantity == 0 or (
                type(quantity) is int and quantity == 0
            ):
                raise ZeroQuantityError(
                    "Товар с нулевым количеством не может быть добавлен"
                )

            if (
                not isinstance(quantity, int)
                or isinstance(quantity, bool)
                or quantity <= 0
            ):
                raise ValueError(
                    "Количество товара должно быть положительным целым числом"
                )

            self.product = product
            self.quantity = quantity
        except ZeroQuantityError as error:
            print(error)
            raise
        else:
            print("Товар добавлен")
        finally:
            print("Обработка добавления товара завершена")

    @property
    def total_quantity(self) -> int:
        """Возвращает количество купленного товара."""
        return self.quantity

    @property
    def total_cost(self) -> float:
        """Рассчитывает итоговую стоимость заказа."""
        return self.product.price * self.quantity

    def __str__(self) -> str:
        """Возвращает информацию о заказе."""
        return (
            f"Заказ: {self.product.name}, "
            f"количество: {self.quantity} шт., "
            f"стоимость: {self.total_cost} руб."
        )


class CategoryIterator:
    """Итератор для перебора товаров категории."""

    def __init__(self, category: Category) -> None:
        """Получает список товаров и устанавливает начальную позицию."""
        self.products = category.get_products()
        self.index = 0

    def __iter__(self) -> "CategoryIterator":
        """Возвращает объект итератора."""
        return self

    def __next__(self) -> Product:
        """Возвращает следующий товар категории."""
        if self.index >= len(self.products):
            raise StopIteration

        product = self.products[self.index]
        self.index += 1
        return product


def load_categories_from_json(filepath: str) -> List[Category]:
    """Загружает категории и товары из JSON-файла."""
    with open(filepath, "r", encoding="utf-8") as file:
        data = json.load(file)

    categories = []

    for cat_data in data:
        products = []

        for prod_data in cat_data["products"]:
            product = Product.new_product(prod_data)
            products.append(product)

        category = Category(
            name=cat_data["name"],
            description=cat_data["description"],
            products=products,
        )

        categories.append(category)

    return categories
