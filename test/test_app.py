import unittest
from pathlib import Path

from app import app


class AppTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        app.config.update(TESTING=True)
        cls.client = app.test_client()

    def test_home_page_is_available(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn("Prédire le départ".encode("utf-8"), response.data)

    def test_valid_prediction_returns_json(self):
        response = self.client.post(
            "/predict",
            data={
                "Age": "42",
                "Account_Manager": "1",
                "Years": "7.22",
                "Num_Sites": "8",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content_type, "application/json")
        self.assertIn(response.get_json()["churn_prediction"], (0, 1))

    def test_missing_prediction_field_returns_bad_request(self):
        response = self.client.post(
            "/predict",
            data={"Age": "42", "Account_Manager": "1", "Years": "7.22"},
        )

        self.assertEqual(response.status_code, 400)

    def test_dockerfile_runs_gunicorn_on_port_5000(self):
        dockerfile = Path("Dockerfile").read_text(encoding="utf-8")

        self.assertIn("EXPOSE 5000", dockerfile)
        self.assertIn('"gunicorn"', dockerfile)
        self.assertIn("0.0.0.0:5000", dockerfile)


if __name__ == "__main__":
    unittest.main()
