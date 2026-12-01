import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

import unittest
from unittest.mock import Mock, patch
from src.calculator import TriangleCalculator
from src.database import TriangleDatabase
from src.controller import Controller
from src.interfaces import ConsoleUserInput, MockExternalService

class TestCalculator(unittest.TestCase):
    def setUp(self): self.calc = TriangleCalculator()
    def test_equilateral(self): self.assertEqual(self.calc.calculate(3,3,3)["type"], "равносторонний")
    def test_invalid(self): self.assertIsNotNone(self.calc.calculate(1,2,3)["error"])

class TestDatabase(unittest.TestCase):
    def test_add_get_delete(self):
        db = TriangleDatabase(); result={"type":"разносторонний","error":None}
        db.add((3,4,5), result); self.assertEqual(db.get((3,4,5)), result)
        db.delete((3,4,5)); self.assertIsNone(db.get((3,4,5)))

class TestInterfaces(unittest.TestCase):
    @patch("builtins.input", side_effect=["3", "4", "5"])
    def test_console_input_is_stubbed(self, mocked_input):
        self.assertEqual(ConsoleUserInput().get_sides(), ("3", "4", "5"))
        self.assertEqual(mocked_input.call_count, 3)

    def test_external_service_records_message(self):
        service = MockExternalService()
        self.assertTrue(service.send("разносторонний"))
        self.assertEqual(service.messages, ["разносторонний"])

class TestControllerIntegration(unittest.TestCase):
    def test_calculates_stores_and_sends(self):
        user=Mock(); user.get_sides.return_value=("3","4","5"); service=Mock(); db=TriangleDatabase()
        result=Controller(user, db, service).run()
        self.assertEqual(result["type"], "разносторонний"); self.assertEqual(service.send.call_count, 1); self.assertIsNotNone(db.get((3,4,5)))
    def test_uses_cached_result(self):
        user=Mock(); user.get_sides.return_value=(3,3,3); service=Mock(); db=TriangleDatabase(); db.add((3,3,3), {"type":"cached","error":None})
        calculator=Mock(); result=Controller(user, db, service, calculator).run()
        self.assertEqual(result["type"], "cached"); calculator.calculate.assert_not_called(); service.send.assert_called_once_with("cached")
    def test_invalid_result_is_saved_and_sent(self):
        user=Mock(); user.get_sides.return_value=(1,2,3); service=Mock(); db=TriangleDatabase()
        result=Controller(user, db, service).run()
        self.assertEqual(result["type"], "не треугольник"); service.send.assert_called_once_with(result["error"]); self.assertEqual(db.get((1,2,3)), result)
    def test_external_failure_does_not_change_result(self):
        user=Mock(); user.get_sides.return_value=(1,1,1); service=Mock(); service.send.return_value=False
        result=Controller(user, TriangleDatabase(), service).run()
        self.assertEqual(result["type"], "равносторонний")

if __name__ == "__main__": unittest.main()



