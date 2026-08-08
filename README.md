# Homework 2: E-commerce

Учебное ядро интернет-магазина, реализованное с применением объектно-ориентированного программирования.

## Функциональность

- `Product` описывает товар: его название, описание, цену и количество на складе.
- `Category` описывает товарную категорию и хранит список объектов `Product`.
- `Category.category_count` автоматически учитывает созданные категории, а
  `Category.product_count` — суммарное число товаров в них.
- `load_category_from_json` загружает категории и товары из `data/products.json`
  и превращает данные JSON в объекты приложения.
- `main.py` создаёт демонстрационные товары и категории и выводит их свойства.
- Тесты проверяют инициализацию сущностей, счётчики и загрузку JSON-данных.

## Структура

- `src/classes.py` — классы и функция загрузки JSON.
- `data/products.json` — исходные данные каталога.
- `tests/test_classes.py` — тесты.
- `htmlcov/index.html` — HTML-отчёт о покрытии тестами.

## Запуск

```bash
poetry install
poetry run python main.py
poetry run pytest
poetry run pytest --cov=src --cov-report=html
```

После команды покрытия откройте `htmlcov/index.html` в браузере.
