import unittest

from cryptography.fernet import Fernet, InvalidToken

from security import (
    generate_salt,
    generate_password,
    encrypt_data,
    decrypt_data,
    derive_keys,
    verify_password,
    validate_master_password
)


class TestSecurity(unittest.TestCase):

    def setUp(self):
        self.key = Fernet.generate_key()
        self.password = "DemoPassword12345!"

    def test_salt_length(self):

        salt = generate_salt()

        self.assertEqual(len(salt), 16)

    def test_unique_salts(self):

        salt1 = generate_salt()
        salt2 = generate_salt()

        self.assertNotEqual(salt1, salt2)

    def test_encryption_decryption(self):

        original = self.password

        encrypted = encrypt_data(original, self.key)

        decrypted = decrypt_data(encrypted, self.key)

        self.assertEqual(
            decrypted.decode("utf-8"),
            original
        )

    def test_encrypted_data_not_plaintext(self):

        encrypted = encrypt_data(
            self.password,
            self.key
        )

        self.assertNotIn(
            self.password.encode("utf-8"),
            encrypted
        )

    def test_wrong_encryption_key(self):

        encrypted = encrypt_data(
            self.password,
            self.key
        )

        wrong_key = Fernet.generate_key()

        with self.assertRaises(InvalidToken):

            decrypt_data(encrypted, wrong_key)

    def test_tampered_ciphertext(self):

        encrypted = encrypt_data(
            self.password,
            self.key
        )

        tampered = b"invalid" + encrypted

        with self.assertRaises(InvalidToken):

            decrypt_data(tampered, self.key)

    def test_password_generation(self):

        password = generate_password(16)

        self.assertEqual(len(password), 16)

    def test_invalid_password_length(self):

        with self.assertRaises(ValueError):

            generate_password(5)

    def test_valid_master_password(self):

        self.assertTrue(
            validate_master_password(self.password)
        )

    def test_short_master_password(self):

        with self.assertRaises(ValueError):

            validate_master_password("short")

    def test_key_derivation_consistency(self):

        salt = generate_salt()

        hash1, key1 = derive_keys(
            self.password,
            salt
        )

        hash2, key2 = derive_keys(
            self.password,
            salt
        )

        self.assertEqual(hash1, hash2)
        self.assertEqual(key1, key2)

    def test_password_verification(self):

        self.assertTrue(
            verify_password(b"example", b"example")
        )

        self.assertFalse(
            verify_password(b"example", b"different")
        )


if __name__ == "__main__":
    unittest.main()