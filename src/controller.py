from .calculator import TriangleCalculator
from .database import TriangleDatabase
from .interfaces import UserInput, ExternalService

class Controller:
    def __init__(self, user_input: UserInput, database: TriangleDatabase, external_service: ExternalService, calculator: TriangleCalculator | None = None):
        self.user_input, self.database, self.external_service = user_input, database, external_service
        self.calculator = calculator or TriangleCalculator()

    def run(self) -> dict:
        sides = self.user_input.get_sides()
        cached = self.database.get(sides)
        result = cached if cached is not None else self.calculator.calculate(*sides)
        if cached is None:
            self.database.add(sides, result)
        message = result["type"] if not result["error"] else result["error"]
        self.external_service.send(message)
        return result
