import unittest
import database
from services import TicketService


class TestTicketService(unittest.TestCase):

    def test_empty_customer_name(self):
        with self.assertRaises(ValueError):
            TicketService.create(
                "",
                "Login problem",
                "High"
            )

    def test_invalid_priority(self):
        with self.assertRaises(ValueError):
            TicketService.create(
                "John",
                "Login problem",
                "Urgent"
            )

    def test_empty_issue(self):
        with self.assertRaises(ValueError):
            TicketService.create(
                "John",
                "",
                "Low"
            )


if __name__ == "__main__":
    unittest.main()
    