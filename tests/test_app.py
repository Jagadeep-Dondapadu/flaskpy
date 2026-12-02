
import unittest
from app import app


class FlaskAppTests(unittest.TestCase):

    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    # Test home API
    def test_home(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)

        data = response.get_json()

        self.assertEqual(
            data["message"],
            "Welcome to My Flask Application!"
        )

    # Test about API
    def test_about(self):
        response = self.client.get("/about")

        self.assertEqual(response.status_code, 200)

        data = response.get_json()

        self.assertEqual(
            data["framework"],
            "Flask"
        )

    # Test addition API
    def test_add(self):
        response = self.client.post(
            "/add",
            json={"num1": 10, "num2": 20}
        )

        self.assertEqual(response.status_code, 200)

        data = response.get_json()

        self.assertEqual(data["result"], 30)

    # Test addition with negative numbers
    def test_add_negative_numbers(self):
        response = self.client.post(
            "/add",
            json={"num1": -5, "num2": 10}
        )

        self.assertEqual(response.status_code, 200)

        data = response.get_json()

        self.assertEqual(data["result"], 5)


if __name__ == "__main__":
    unittest.main()
