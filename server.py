"""Простое веб-приложение без фреймворков."""

from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs


BASE_DIR = Path(__file__).resolve().parent
TEMPLATES_DIR = BASE_DIR / "templates"
HOST = "localhost"
PORT = 8000


def read_template(filename: str) -> bytes:
    """Прочитать HTML-шаблон через контекстный менеджер."""
    with open(TEMPLATES_DIR / filename, "rb") as file:
        return file.read()


class HomeworkHandler(BaseHTTPRequestHandler):
    """Обработчик GET и POST-запросов для домашнего задания."""

    def _send_html(self, content: bytes, status: int = 200) -> None:
        """Отправить HTML-ответ с корректным Content-Type."""
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def do_GET(self) -> None:
        """Вернуть HTML-страницу на GET-запрос."""
        if self.path == "/404":
            self._send_html(read_template("404.html"), status=404)
            return
        if self.path == "/500":
            self._send_html(read_template("500.html"), status=500)
            return

        self._send_html(read_template("contacts.html"))

    def do_POST(self) -> None:
        """Принять данные формы и вывести их в консоль."""
        content_length = int(self.headers.get("Content-Length", 0))
        raw_data = self.rfile.read(content_length).decode("utf-8")
        form_data = parse_qs(raw_data)
        print("Получен POST-запрос:", flush=True)
        for key, value in form_data.items():
            print(f"{key}: {', '.join(value)}", flush=True)
        self._send_html(read_template("contacts.html"))


def run() -> None:
    """Запустить локальный HTTP-сервер."""
    server = HTTPServer((HOST, PORT), HomeworkHandler)
    print(f"Сервер запущен: http://{HOST}:{PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nСервер остановлен.")
    finally:
        server.server_close()


if __name__ == "__main__":
    run()
