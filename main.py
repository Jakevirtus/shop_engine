from src.models import (
    BaseProduct,
    BaseProductStorage,
    Category,
    LawnGrass,
    Order,
    Product,
    Smartphone,
    ZeroQuantityError,
)

if __name__ == "__main__":
    # Проверка исключения при создании товара с нулевым количеством
    try:
        Product("Бракованный товар", "Неверное количество", 1000.0, 0)
    except ValueError as error:
        print(f"Возникла ошибка ValueError: {error}")
    else:
        print("Не возникла ошибка ValueError")

    # Создание обычных товаров
    product1 = Product(
        "Samsung Galaxy S23 Ultra",
        "256GB, Серый цвет, 200MP камера",
        180000.0,
        5,
    )

    product2 = Product(
        "Iphone 15",
        "512GB, Gray space",
        210000.0,
        8,
    )

    product3 = Product(
        "Xiaomi Redmi Note 11",
        "1024GB, Синий",
        31000.0,
        14,
    )

    print("\nИнформация о товарах:")

    for product in [product1, product2, product3]:
        print(product.name)
        print(product.description)
        print(product.price)
        print(product.quantity)

    # Создание категории смартфонов
    category1 = Category(
        "Смартфоны",
        (
            "Смартфоны, как средство не только коммуникации, "
            "но и получения дополнительных функций "
            "для удобства жизни"
        ),
        [product1, product2, product3],
    )

    print("\nПервая категория:")
    print(category1.name == "Смартфоны")
    print(category1.description)
    print(len(category1.get_products()))
    print(category1.category_count)
    print(category1.product_count)

    # Создание категории телевизоров
    product4 = Product(
        '55" QLED 4K',
        "Фоновая подсветка",
        123000.0,
        7,
    )

    category2 = Category(
        "Телевизоры",
        (
            "Современный телевизор, который позволяет "
            "наслаждаться просмотром, станет вашим "
            "другом и помощником"
        ),
        [product4],
    )

    print("\nВторая категория:")
    print(category2.name)
    print(category2.description)
    print(len(category2.get_products()))
    print(category2.products)

    print(Category.category_count)
    print(Category.product_count)

    # Проверка наследования от абстрактного класса
    print("\nПроверка наследования:")

    print(isinstance(product1, BaseProduct))
    print(isinstance(product1, Product))

    # Создание смартфонов
    smartphone1 = Smartphone(
        "Samsung Galaxy S23 Ultra",
        "256GB, Серый цвет, 200MP камера",
        180000.0,
        5,
        95.5,
        "S23 Ultra",
        256,
        "Серый",
    )

    smartphone2 = Smartphone(
        "Iphone 15",
        "512GB, Gray space",
        210000.0,
        8,
        98.2,
        "15",
        512,
        "Gray space",
    )

    smartphone3 = Smartphone(
        "Xiaomi Redmi Note 11",
        "1024GB, Синий",
        31000.0,
        14,
        90.3,
        "Note 11",
        1024,
        "Синий",
    )

    print("\nИнформация о смартфонах:")

    for smartphone in [smartphone1, smartphone2, smartphone3]:
        print(smartphone.name)
        print(smartphone.description)
        print(smartphone.price)
        print(smartphone.quantity)
        print(smartphone.efficiency)
        print(smartphone.model)
        print(smartphone.memory)
        print(smartphone.color)

    print(isinstance(smartphone1, BaseProduct))

    # Создание газонной травы
    grass1 = LawnGrass(
        "Газонная трава",
        "Элитная трава для газона",
        500.0,
        20,
        "Россия",
        "7 дней",
        "Зеленый",
    )

    grass2 = LawnGrass(
        "Газонная трава 2",
        "Выносливая трава",
        450.0,
        15,
        "США",
        "5 дней",
        "Темно-зеленый",
    )

    print("\nИнформация о газонной траве:")

    for grass in [grass1, grass2]:
        print(grass.name)
        print(grass.description)
        print(grass.price)
        print(grass.quantity)
        print(grass.country)
        print(grass.germination_period)
        print(grass.color)

    print(isinstance(grass1, BaseProduct))

    # Сложение товаров
    print("\nПроверка сложения:")

    smartphone_sum = smartphone1 + smartphone2
    print(smartphone_sum)

    grass_sum = grass1 + grass2
    print(grass_sum)

    try:
        smartphone1 + grass1
    except TypeError:
        print("Возникла ошибка TypeError при попытке сложения")
    else:
        print("Не возникла ошибка TypeError при попытке сложения")

    # Создание категорий для классов-наследников
    category_smartphones = Category(
        "Современные смартфоны",
        "Высокотехнологичные смартфоны",
        [smartphone1, smartphone2],
    )

    category_grass = Category(
        "Газонная трава",
        "Различные виды газонной травы",
        [grass1, grass2],
    )

    category_smartphones.add_product(smartphone3)

    print("\nСодержимое категории смартфонов:")
    print(category_smartphones.products)

    print("\nСодержимое категории газонной травы:")
    print(category_grass.products)

    print("\nОбщее количество категорий и товаров:")
    print(Category.category_count)
    print(Category.product_count)

    try:
        category_smartphones.add_product("Not a product")
    except TypeError:
        print("Возникла ошибка TypeError при добавлении не продукта")
    else:
        print("Не возникла ошибка TypeError при добавлении не продукта")

    # Дополнительное задание: работа с заказами
    print("\nСоздание заказов:")

    order1 = Order(smartphone1, 2)
    order2 = Order(grass1, 3)

    print(order1)
    print(order2)

    print("\nИнформация о первом заказе:")
    print(order1.product.name)
    print(order1.total_quantity)
    print(order1.total_cost)

    print("\nИнформация о втором заказе:")
    print(order2.product.name)
    print(order2.total_quantity)
    print(order2.total_cost)

    # Проверка общего абстрактного класса
    print("\nПроверка BaseProductStorage:")

    print(isinstance(order1, BaseProductStorage))
    print(isinstance(category_smartphones, BaseProductStorage))

    # Расчёт количества и стоимости товаров в категории
    print("\nСтатистика категории смартфонов:")

    print(category_smartphones.total_quantity)
    print(category_smartphones.total_cost)

    # Проверка запрета некорректного заказа
    print("\nПроверка некорректного заказа:")

    try:
        Order(smartphone1, -2)
    except ValueError:
        print("Возникла ошибка ValueError при создании заказа")
    else:
        print("Не возникла ошибка ValueError при создании заказа")

    # Проверка средней цены товаров
    print("\nСредняя цена товаров:")
    print(category1.middle_price())

    category_empty = Category("Пустая категория", "Без товаров", [])
    print(category_empty.middle_price())

    # Проверка пользовательского исключения
    print("\nПроверка добавления товара с нулевым количеством:")
    unavailable_product = Product("Нет в наличии", "Описание", 1000.0, 1)
    unavailable_product.quantity = 0

    try:
        category_empty.add_product(unavailable_product)
    except ZeroQuantityError:
        pass

    try:
        Order(unavailable_product, 1)
    except ZeroQuantityError:
        pass

    try:
        Order(product1, 0)
    except ZeroQuantityError:
        pass

    category_empty.add_product(product1)
    Order(product1, 1)
