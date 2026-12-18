import unittest
import tempfile

from pathlib import Path
from unittest.mock import patch

import database

from auth import AuthManager
from vault import VaultManager


class TestVault(unittest.TestCase):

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

        self.vault = VaultManager(self.auth)

    def login_test_user(self):

        username = "vaultuser"
        password = "SecureVaultTest123!"

        self.auth.register(
            username,
            password,
            password
        )

        self.auth.login(
            username,
            password
        )

    def test_password_generator(self):

        password = self.vault.generate_password(16)

        self.assertEqual(
            len(password),
            16
        )

    def test_invalid_password_length(self):

        with self.assertRaises(ValueError):

            self.vault.generate_password(5)

    def test_empty_website(self):

        with self.assertRaises(ValueError):

            self.vault.validate_credential(
                "",
                "demo_user",
                "DemoPassword123!"
            )

    def test_empty_username(self):

        with self.assertRaises(ValueError):

            self.vault.validate_credential(
                "Example Website",
                "",
                "DemoPassword123!"
            )

    def test_empty_password(self):

        with self.assertRaises(ValueError):

            self.vault.validate_credential(
                "Example Website",
                "demo_user",
                ""
            )

    def test_unauthenticated_access(self):

        with self.assertRaises(PermissionError):

            self.vault.get_passwords()

    def test_unauthenticated_add(self):

        with self.assertRaises(PermissionError):

            self.vault.add_password(
                "Example Website",
                "demo_user",
                "DemoPassword123!"
            )

    def test_add_password(self):

        self.login_test_user()

        self.vault.add_password(
            "Example Website",
            "demo_user",
            "DemoPassword123!",
            "Test credential"
        )

        records = self.vault.get_passwords()

        self.assertEqual(len(records), 1)

        self.assertEqual(
            records[0]["website"],
            "Example Website"
        )

    def test_search_password(self):

        self.login_test_user()

        self.vault.add_password(
            "GitHub",
            "demo_user",
            "DemoPassword123!"
        )

        results = self.vault.search_passwords(
            "GitHub"
        )

        self.assertEqual(
            len(results),
            1
        )

    def test_access_after_logout(self):

        self.login_test_user()

        self.auth.logout()

        with self.assertRaises(PermissionError):

            self.vault.get_passwords()


if __name__ == "__main__":
    unittest.main()