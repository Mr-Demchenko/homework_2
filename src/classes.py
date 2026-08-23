import json
from abc import ABC, abstractmethod


class BaseProduct(ABC):
    @abstractmethod
    def __init__(self, *args, **kwargs):
        """Инициализирует общий набор свойств товара."""


class ProductLoggingMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        print(repr(self))


class Product(ProductLoggingMixin, BaseProduct):
    def __init__(self, name: str, description: str, price: float, quantity: int):
        if quantity == 0:
            raise ValueError("Товар с нулевым количеством не может быть добавлен")
        self.name = name
        self.description = description
        self.__price = price
        self.quantity = quantity
        super().__init__()

    def __repr__(self) -> str:
        """Возвращает параметры, с которыми создан товар."""
        return (
            f"{self.__class__.__name__}({self.name!r}, {self.description!r}, "
            f"{self.price!r}, {self.quantity!r})"
        )

    def __str__(self) -> str:
        """Возвращает товар в формате для отображения."""
        return f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт."

    def __add__(self, other: "Product") -> float:
        """Возвращает общую стоимость товаров на складе."""
        if type(self) is not type(other):
            raise TypeError("Можно складывать только товары одного класса")
        return self.price * self.quantity + other.price * other.quantity

    @property
    def price(self) -> float:
        """Возвращает цену товара."""
        return self.__price

    @price.setter
    def price(self, new_price: float) -> None:
        """Изменяет цену, если новое значение положительное."""
        if new_price > 0:
            self.__price = new_price
        else:
            print("Цена не должна быть нулевая или отрицательная")

    @classmethod
    def new_product(cls, product_data: dict) -> "Product":
        """Создаёт товар из словаря с его характеристиками."""
        return cls(
            product_data["name"],
            product_data["description"],
            product_data["price"],
            product_data["quantity"],
        )


class Smartphone(Product):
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
    ):
        super().__init__(name, description, price, quantity)
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color


class LawnGrass(Product):
    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        country: str,
        germination_period: str,
        color: str,
    ):
        super().__init__(name, description, price, quantity)
        self.country = country
        self.germination_period = germination_period
        self.color = color


class Category:
    category_count = 0
    product_count = 0

    def __init__(self, name: str, description: str, products: list[Product]):
        self.name = name
        self.description = description
        self.__products = products

        Category.category_count += 1
        Category.product_count += len(self.__products)

    def add_product(self, product: Product) -> None:
        """Добавляет товар в категорию и обновляет общий счётчик."""
        if not isinstance(product, Product):
            raise TypeError("В категорию можно добавить только объект Product")
        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self) -> str:
        """Возвращает товары категории в формате для вывода."""
        return "".join(f"{product}\n" for product in self.__products)

    def __str__(self) -> str:
        """Возвращает категорию и общее количество товаров на складе."""
        total_quantity = sum(product.quantity for product in self.__products)
        return f"{self.name}, количество продуктов: {total_quantity} шт."

    def middle_price(self) -> float:
        """Возвращает среднюю цену товаров или ноль для пустой категории."""
        try:
            return sum(product.price for product in self.__products) / len(
                self.__products
            )
        except ZeroDivisionError:
            return 0


def load_category_from_json(file_name: str) -> list[Category]:
    with open(file_name, 'r', encoding='utf-8') as json_file:
        data = json.load(json_file)

    categories = []

    for category_data in data:
        products = []

        for product_data in category_data.get('products', []):
            products.append(
                Product(
                    product_data.get('name'),
                    product_data.get('description'),
                    product_data.get('price'),
                    product_data.get('quantity'),
                )
            )

        categories.append(
            Category(
                category_data.get('name'),
                category_data.get('description'),
                products,
            )
        )

    return categories
