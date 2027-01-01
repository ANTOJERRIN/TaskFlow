"""Offline checks for the deployed Flask API entry point."""
import unittest
from unittest.mock import patch
from psycopg import OperationalError
from backend.app import create_app

class ApiBoundaryTests(unittest.TestCase):
    def setUp(self):
        self.client = create_app().test_client()

    def test_task_access_requires_a_session_and_is_not_cached(self):
        with patch("backend.app.transaction") as database:
            response = self.client.get("/api/tasks")
            self.assertEqual(response.status_code, 401)
            self.assertEqual(response.headers["Cache-Control"], "no-store")
            self.assertIn("error", response.json)
            database.assert_not_called()

    def test_cross_origin_mutation_is_rejected_before_database_access(self):
        with patch("backend.app.transaction") as database:
            response = self.client.post("/api/tasks", json={"title": "Task"},
                                        headers={"Origin": "https://other.example"})
            self.assertEqual(response.status_code, 403)
            database.assert_not_called()

    def test_health_database_failure_returns_a_safe_unavailable_response(self):
        with patch("backend.app.transaction", side_effect=OperationalError("private details")):
            response = self.client.get("/api/health")
            self.assertEqual(response.status_code, 503)
            self.assertEqual(response.json, {"error": "Task database unavailable."})

if __name__ == "__main__":
    unittest.main()
