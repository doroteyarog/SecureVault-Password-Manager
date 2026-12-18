import os
import hashlib
import base64
import hmac
import secrets
import string

from cryptography.fernet import Fernet


# ==========================================
# SECURITY CONFIGURATION
# ==========================================

KDF_ITERATIONS = 600000
SALT_LENGTH = 16
MIN_PASSWORD_LENGTH = 15


# ==========================================
# SALT GENERATION
# ==========================================

def generate_salt():
    """Generate a cryptographically secure random salt."""

    return os.urandom(SALT_LENGTH)


# ==========================================
# MASTER PASSWORD VALIDATION
# ==========================================

def validate_master_password(password):
    """Validate the master password length."""

    if len(password) < MIN_PASSWORD_LENGTH:
        raise ValueError(
            "Master password must contain at least 15 characters."
        )

    return True


# ==========================================
# KEY DERIVATION
# ==========================================

def derive_keys(password, salt, iterations=KDF_ITERATIONS):
    """
    Derive separate authentication and encryption keys
    using PBKDF2-HMAC-SHA256.
    """

    if not isinstance(password, str) or not password:
        raise ValueError("Password cannot be empty.")

    if not isinstance(salt, bytes) or len(salt) != SALT_LENGTH:
        raise ValueError("Invalid cryptographic salt.")

    if not isinstance(iterations, int) or iterations <= 0:
        raise ValueError("Invalid iteration count.")

    # Derive master key from password and salt
    master_key = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        iterations,
        dklen=32
    )

    # Derive separate authentication verifier
    authentication_hash = hmac.new(
        master_key,
        b"SecureVault-authentication",
        hashlib.sha256
    ).digest()

    # Derive separate encryption material
    encryption_material = hmac.new(
        master_key,
        b"SecureVault-encryption",
        hashlib.sha256
    ).digest()

    # Convert encryption material into Fernet-compatible key
    encryption_key = base64.urlsafe_b64encode(
        encryption_material
    )

    return authentication_hash, encryption_key


# ==========================================
# PASSWORD VERIFICATION
# ==========================================

def verify_password(stored_hash, calculated_hash):
    """Compare authentication verifiers securely."""

    return hmac.compare_digest(
        stored_hash,
        calculated_hash
    )


# ==========================================
# DATA ENCRYPTION
# ==========================================

def encrypt_data(data, encryption_key):
    """Encrypt data using Fernet authenticated encryption."""

    if isinstance(data, str):
        data = data.encode("utf-8")

    cipher = Fernet(encryption_key)

    return cipher.encrypt(data)


# ==========================================
# DATA DECRYPTION
# ==========================================

def decrypt_data(encrypted_data, encryption_key):
    """Decrypt authenticated credential data."""

    cipher = Fernet(encryption_key)

    return cipher.decrypt(encrypted_data)


# ==========================================
# RANDOM PASSWORD GENERATOR
# ==========================================

def generate_password(length=16):
    """Generate a cryptographically secure random password."""

    if not isinstance(length, int) or not 12 <= length <= 128:
        raise ValueError(
            "Password length must be between 12 and 128."
        )

    characters = (
        string.ascii_letters
        + string.digits
        + string.punctuation
    )

    return "".join(
        secrets.choice(characters)
        for _ in range(length)
    )