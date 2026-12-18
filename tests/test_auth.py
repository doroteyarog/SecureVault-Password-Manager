import unittest
import tempfile

from pathlib import Path
from unittest.mock import patch

import database

from auth import AuthManager


class TestAuthentication(unittest.TestCase):

    def setUp(self):

        self.temp_dir = tempfile.TemporaryDirectory()

        self.addCleanup(self.temp_dir.cleanup)

        self.test_db = (
            Path(self.temp_dir.name) / "test_vault.db"
        )

        self.db_patch = patch.multiple(
            database,
            DB_PATH=self.test_db,
            DATA_DIR=Path(self.temp_dir.name)
        )

        self.db_patch.start()

        self.addCleanup(self.db_patch.stop)

        database.initialize_database()

        self.auth = AuthManager()

        self.username = "testuser"

        self.password = "SecureTestPassword123!"

    def register_test_user(self):

        self.auth.register(
            self.username,
            self.password,
            self.password
        )

    def test_initial_session(self):

        self.assertFalse(
            self.auth.is_logged_in()
        )

    def test_valid_registration(self):

        self.register_test_user()

        user = database.get_user(self.username)

        self.assertIsNotNone(user)

    def test_empty_username(self):

        with self.assertRaises(ValueError):

            self.auth.register(
                "",
                self.password,
                self.password
            )

    def test_short_password(self):

        with self.assertRaises(ValueError):

            self.auth.register(
                "testuser",
                "123",
                "123"
            )

    def test_password_mismatch(self):

        with self.assertRaises(ValueError):

            self.auth.register(
                "testuser",
                self.password,
                "DifferentPassword123!"
            )

    def test_valid_login(self):

        self.register_test_user()

        self.auth.login(
            self.username,
            self.password
        )

        self.assertTrue(
            self.auth.is_logged_in()
        )

    def test_invalid_login(self):

        self.register_test_user()

        try:

            self.auth.login(
                self.username,
                "IncorrectPassword123!"
            )

        except ValueError:
            pass

        self.assertFalse(
            self.auth.is_logged_in()
        )

    def test_logout(self):

        self.register_test_user()

        self.auth.login(
            self.username,
            self.password
        )

        self.auth.logout()

        self.assertFalse(
            self.auth.is_logged_in()
        )

        self.assertIsNone(
            self.auth.encryption_key
        )

    def test_unauthenticated_user_access(self):

        with self.assertRaises(PermissionError):

            self.auth.get_current_user()

    def test_unauthenticated_key_access(self):

        with self.assertRaises(PermissionError):

            self.auth.get_encryption_key()


if __name__ == "__main__":
    unittest.main()