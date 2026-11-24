from __future__ import annotations
import math
from typing import Any

class TriangleCalculator:
    """Validates sides and determines triangle type."""
    def calculate(self, side1: Any, side2: Any, side3: Any) -> dict:
        try:
            sides = tuple(float(value) for value in (side1, side2, side3))
        except (TypeError, ValueError):
            return {"type": None, "error": "Стороны должны быть числами"}
        if not all(math.isfinite(value) for value in sides):
            return {"type": None, "error": "Стороны должны быть конечными числами"}
        if not all(value > 0 for value in sides):
            return {"type": None, "error": "Стороны должны быть положительными"}
        a, b, c = sides
        if a + b <= c or a + c <= b or b + c <= a:
            return {"type": "не треугольник", "error": "Нарушено неравенство треугольника"}
        if a == b == c:
            triangle_type = "равносторонний"
        elif a == b or a == c or b == c:
            triangle_type = "равнобедренный"
        else:
            triangle_type = "разносторонний"
        return {"type": triangle_type, "error": None}
