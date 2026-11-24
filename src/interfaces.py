from abc import ABC, abstractmethod

class UserInput(ABC):
    @abstractmethod
    def get_sides(self) -> tuple[str, str, str]: ...

class ExternalService(ABC):
    @abstractmethod
    def send(self, message: str) -> bool: ...

class ConsoleUserInput(UserInput):
    def get_sides(self) -> tuple[str, str, str]:
        return (input("Сторона A: "), input("Сторона B: "), input("Сторона C: "))

class MockExternalService(ExternalService):
    def __init__(self): self.messages: list[str] = []
    def send(self, message: str) -> bool:
        self.messages.append(message)
        return True
