# Homework 2: Bootstrap and HTTP server

Учебный проект без фреймворков: Bootstrap-страницы и простой HTTP-сервер на
стандартной библиотеке Python.

## Что есть в проекте

- `templates/index.html` — главная страница с хедером, боди и футером.
- `templates/contacts.html` — страница контактов с формой.
- `templates/404.html` и `templates/500.html` — дополнительные страницы ошибок.
- `server.py` — сервер, который возвращает HTML и принимает POST-запросы.

## Запуск

```bash
python3 server.py
```

После запуска откройте:

```text
http://localhost:8000/
http://localhost:8000/contacts
```

Любой GET-запрос возвращает страницу контактов с заголовком
`Content-Type: text/html`.

Форма на странице контактов отправляет POST-запрос, а сервер печатает полученные
данные в консоль.
