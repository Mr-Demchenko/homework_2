import pytest

from src.classes import (
    BaseProduct,
    Category,
    LawnGrass,
    Product,
    Smartphone,
    load_category_from_json,
)


@pytest.fixture(autouse=True)
def reset_category_counts():
    Category.category_count = 0
    Category.product_count = 0


@pytest.fixture
def products():
    return [
        Product("Мышь", "Беспроводная мышь", 25.99, 50),
        Product("Клавиатура", "Механическая клавиатура", 89.99, 30),
    ]


def test_product_initialization():
    product = Product("Ноутбук", "Мощный ноутбук для работы", 1500.50, 10)

    assert product.name == "Ноутбук"
    assert product.description == "Мощный ноутбук для работы"
    assert product.price == 1500.50
    assert product.quantity == 10


def test_product_with_zero_quantity_raises_value_error():
    with pytest.raises(
        ValueError, match="Товар с нулевым количеством не может быть добавлен"
    ):
        Product("Бракованный товар", "Неверное количество", 1000.0, 0)


def test_base_product_cannot_be_instantiated():
    with pytest.raises(TypeError):
        BaseProduct("Товар", "Описание", 100, 1)


def test_product_logging_mixin(capsys):
    Product("Продукт1", "Описание продукта", 1200, 10)

    assert capsys.readouterr().out == (
        "Product('Продукт1', 'Описание продукта', 1200, 10)\n"
    )


def test_product_string_representation():
    product = Product("Мышь", "Беспроводная мышь", 25.99, 50)

    assert str(product) == "Мышь, 25.99 руб. Остаток: 50 шт."


def test_product_addition():
    first_product = Product("Мышь", "Беспроводная мышь", 100, 10)
    second_product = Product("Клавиатура", "Механическая клавиатура", 200, 2)

    assert first_product + second_product == 1400


def test_product_addition_with_different_types_raises_type_error():
    smartphone = Smartphone(
        "Samsung Galaxy S23 Ultra",
        "Флагманский смартфон",
        180000.0,
        5,
        95.5,
        "S23 Ultra",
        256,
        "Серый",
    )
    lawn_grass = LawnGrass(
        "Газонная трава",
        "Элитная трава для газона",
        500.0,
        20,
        "Россия",
        "7 дней",
        "Зелёный",
    )

    with pytest.raises(TypeError):
        smartphone + lawn_grass


def test_smartphone_initialization():
    smartphone = Smartphone(
        "Samsung Galaxy S23 Ultra",
        "Флагманский смартфон",
        180000.0,
        5,
        95.5,
        "S23 Ultra",
        256,
        "Серый",
    )

    assert isinstance(smartphone, Product)
    assert smartphone.efficiency == 95.5
    assert smartphone.model == "S23 Ultra"
    assert smartphone.memory == 256
    assert smartphone.color == "Серый"


def test_lawn_grass_initialization():
    lawn_grass = LawnGrass(
        "Газонная трава",
        "Элитная трава для газона",
        500.0,
        20,
        "Россия",
        "7 дней",
        "Зелёный",
    )

    assert isinstance(lawn_grass, Product)
    assert lawn_grass.country == "Россия"
    assert lawn_grass.germination_period == "7 дней"
    assert lawn_grass.color == "Зелёный"


def test_category_initialization(products):
    category = Category("Периферия", "Компьютерная периферия", products)

    assert category.name == "Периферия"
    assert category.description == "Компьютерная периферия"
    assert category.products == (
        "Мышь, 25.99 руб. Остаток: 50 шт.\n"
        "Клавиатура, 89.99 руб. Остаток: 30 шт.\n"
    )


def test_category_string_representation(products):
    category = Category("Периферия", "Компьютерная периферия", products)

    assert str(category) == "Периферия, количество продуктов: 80 шт."


def test_middle_price(products):
    category = Category("Периферия", "Компьютерная периферия", products)

    assert category.middle_price() == pytest.approx(57.99)


def test_middle_price_for_empty_category():
    category = Category("Пустая категория", "Нет товаров", [])

    assert category.middle_price() == 0


def test_category_count(products):
    Category("Периферия", "Компьютерная периферия", products)
    Category("Пустая категория", "Нет товаров", [])

    assert Category.category_count == 2


def test_product_count(products):
    Category("Периферия", "Компьютерная периферия", products)

    assert Category.product_count == 2


def test_add_product(products):
    category = Category("Периферия", "Компьютерная периферия", products)
    product = Product("Монитор", "27-дюймовый монитор", 299.99, 15)

    result = category.add_product(product)

    assert result is None
    assert Category.product_count == 3
    assert category.products.endswith("Монитор, 299.99 руб. Остаток: 15 шт.\n")


def test_add_product_rejects_non_product(products):
    category = Category("Периферия", "Компьютерная периферия", products)

    with pytest.raises(TypeError):
        category.add_product("Не товар")


def test_new_product():
    product_data = {
        "name": "Ноутбук",
        "description": "Мощный ноутбук для работы",
        "price": 1500.50,
        "quantity": 10,
    }

    product = Product.new_product(product_data)

    assert isinstance(product, Product)
    assert product.name == "Ноутбук"
    assert product.price == 1500.50


def test_product_price_setter(capsys):
    product = Product("Ноутбук", "Мощный ноутбук для работы", 1500.50, 10)
    capsys.readouterr()

    product.price = 1200
    assert product.price == 1200

    product.price = 0
    assert product.price == 1200
    assert capsys.readouterr().out == "Цена не должна быть нулевая или отрицательная\n"

    product.price = -1
    assert product.price == 1200
    assert capsys.readouterr().out == "Цена не должна быть нулевая или отрицательная\n"


def test_load_categories_from_json():
    categories = load_category_from_json("data/products.json")

    assert len(categories) == 2
    assert categories[0].name == "Смартфоны"
    assert "Samsung Galaxy C23 Ultra, 180000.0 руб. Остаток: 5 шт." in categories[0].products
