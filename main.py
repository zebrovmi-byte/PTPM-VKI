"""Запуск сквозного сценария лабораторной работы №3."""
from src.controller import Controller
from src.database import TriangleDatabase
from src.interfaces import ConsoleUserInput, ExternalService


class ConsoleExternalService(ExternalService):
    """Имитация отправки результата сторонней зависимости."""

    def send(self, message: str) -> bool:
        print(f"[Внешний сервис] Отправлено: {message}")
        return True


def main() -> None:
    print("Лабораторная работа №3 — определение типа треугольника")
    print("Введите три стороны. Для выхода нажмите Ctrl+C.")
    database = TriangleDatabase("triangles.db")
    controller = Controller(ConsoleUserInput(), database, ConsoleExternalService())
    try:
        while True:
            result = controller.run()
            if result["error"]:
                print(f"Ошибка: {result['error']}")
            else:
                print(f"Результат: {result['type']}")
    except (KeyboardInterrupt, EOFError):
        print("\nРабота завершена.")
    finally:
        database.close()


if __name__ == "__main__":
    main()
