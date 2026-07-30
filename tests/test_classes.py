import pytest

from src.classes import Category, Product, load_category_from_json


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


def test_category_initialization(products):
    category = Category("Периферия", "Компьютерная периферия", products)

    assert category.name == "Периферия"
    assert category.description == "Компьютерная периферия"
    assert category.products == products


def test_category_count(products):
    Category("Периферия", "Компьютерная периферия", products)
    Category("Пустая категория", "Нет товаров", [])

    assert Category.category_count == 2


def test_product_count(products):
    Category("Периферия", "Компьютерная периферия", products)

    assert Category.product_count == 2


def test_load_categories_from_json():
    categories = load_category_from_json("data/products.json")

    assert len(categories) == 2
    assert categories[0].name == "Смартфоны"
    assert len(categories[0].products) == 3
    assert isinstance(categories[0].products[0], Product)
