import os
import re
import tempfile
import unittest
from pathlib import Path
from contextlib import closing

from werkzeug.security import check_password_hash

import database

os.environ.setdefault("SECRET_KEY", "test-only-secret-key")


class AuthenticationTests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.temp_dir = tempfile.TemporaryDirectory()
        cls.original_database = database.DATABASE
        database.DATABASE = Path(cls.temp_dir.name) / "test.db"

        from app import app

        cls.app = app
        cls.app.config["TESTING"] = True

    @classmethod
    def tearDownClass(cls):
        database.DATABASE = cls.original_database
        cls.temp_dir.cleanup()

    def setUp(self):
        self.client = self.app.test_client()

        with closing(database.get_db_connection()) as connection:
            connection.execute("DELETE FROM users")
            connection.commit()

    def get_csrf_token(self, path):
        response = self.client.get(path)
        match = re.search(
            r'name="csrf_token"\s+value="([^"]+)"',
            response.get_data(as_text=True)
        )
        self.assertIsNotNone(match)
        return match.group(1)

    def register(self, **changes):
        data = {
            "full_name": "Test Student",
            "email": "student@example.com",
            "password": "Test1234",
            "confirm_password": "Test1234",
            "role": "participant",
            "csrf_token": self.get_csrf_token("/register")
        }

        data.update(changes)

        return self.client.post("/register", data=data)

    def login(self, password="Test1234"):
        return self.client.post("/login", data={
            "email": "student@example.com",
            "password": password,
            "csrf_token": self.get_csrf_token("/login")
        })

    def test_successful_registration(self):
        response = self.register()
        self.assertEqual(response.status_code, 302)

        with closing(database.get_db_connection()) as connection:
            user = connection.execute(
                "SELECT * FROM users WHERE email = ?",
                ("student@example.com",)
            ).fetchone()

        self.assertIsNotNone(user)
        self.assertEqual(user["role"], "participant")

    def test_duplicate_email(self):
        self.register()
        response = self.register()
        self.assertEqual(response.status_code, 409)

    def test_password_mismatch(self):
        response = self.register(
            confirm_password="Different123"
        )
        self.assertEqual(response.status_code, 400)

    def test_short_password(self):
        response = self.register(
            password="123",
            confirm_password="123"
        )
        self.assertEqual(response.status_code, 400)

    def test_invalid_role(self):
        response = self.register(role="admin")
        self.assertEqual(response.status_code, 400)

    def test_password_hashing(self):
        self.register()

        with closing(database.get_db_connection()) as connection:
            user = connection.execute(
                "SELECT password_hash FROM users"
            ).fetchone()

        self.assertNotEqual(user["password_hash"], "Test1234")
        self.assertTrue(
            check_password_hash(
                user["password_hash"], "Test1234"
            )
        )

    def test_successful_login(self):
        self.register()
        response = self.login()
        self.assertEqual(response.status_code, 302)

        with self.client.session_transaction() as session:
            self.assertIn("user_id", session)
            self.assertEqual(session["role"], "participant")

    def test_invalid_credentials(self):
        self.register()
        response = self.login(password="WrongPassword")
        self.assertEqual(response.status_code, 401)

        with self.client.session_transaction() as session:
            self.assertNotIn("user_id", session)

    def test_organizer_registration_and_login(self):
        response = self.register(role="organizer")
        self.assertEqual(response.status_code, 302)

        response = self.login()
        self.assertEqual(response.status_code, 302)

        with self.client.session_transaction() as session:
            self.assertEqual(session["role"], "organizer")

    def test_logout(self):
        self.register()
        self.login()

        response = self.client.post("/logout", data={
            "csrf_token": self.get_csrf_token("/")
        })

        self.assertEqual(response.status_code, 302)

        with self.client.session_transaction() as session:
            self.assertNotIn("user_id", session)

    def test_csrf_protection(self):
        response = self.client.post("/login", data={
            "email": "student@example.com",
            "password": "Test1234"
        })

        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main()