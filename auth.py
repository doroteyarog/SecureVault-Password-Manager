import sqlite3

import database
import security


class AuthManager:

    # ==========================================
    # INITIALISE SESSION
    # ==========================================

    def __init__(self):
        """Initialize an unauthenticated session."""

        self.current_user_id = None
        self.current_username = None
        self.encryption_key = None

    # ==========================================
    # USER REGISTRATION
    # ==========================================

    def register(self, username, password, confirmation):
        """Register a new user account."""

        username = username.strip()

        if not username:
            raise ValueError("Username is required.")

        if len(username) > 100:
            raise ValueError("Username is too long.")

        if password != confirmation:
            raise ValueError("Passwords do not match.")

        security.validate_master_password(password)

        # Check whether username already exists
        if database.user_exists(username):
            raise ValueError("Username already exists.")

        # Generate a unique cryptographic salt
        salt = security.generate_salt()

        iterations = security.KDF_ITERATIONS

        # Derive authentication and encryption material
        password_hash, _ = security.derive_keys(
            password,
            salt,
            iterations
        )

        try:

            database.create_user(
                username,
                password_hash,
                salt,
                iterations
            )

            return True

        except sqlite3.IntegrityError as error:

            raise ValueError(
                "Unable to register account."
            ) from error

    # ==========================================
    # USER LOGIN
    # ==========================================

    def login(self, username, password):
        """Authenticate an existing user."""

        # Clear any previous session
        self.logout()

        username = username.strip()

        if not username or not password:
            raise ValueError(
                "Username and password are required."
            )

        # Retrieve user information
        user = database.get_user(username)

        if user is None:
            raise ValueError(
                "Invalid username or master password."
            )

        # Retrieve stored authentication information
        stored_hash = user["password_hash"]

        salt = user["salt"]

        iterations = user["kdf_iterations"]

        # Derive keys from supplied password
        calculated_hash, encryption_key = security.derive_keys(
            password,
            salt,
            iterations
        )

        # Verify master password
        if not security.verify_password(
            stored_hash,
            calculated_hash
        ):
            raise ValueError(
                "Invalid username or master password."
            )

        # Create authenticated session
        self.current_user_id = user["user_id"]

        self.current_username = user["username"]

        self.encryption_key = encryption_key

        return True

    # ==========================================
    # USER LOGOUT
    # ==========================================

    def logout(self):
        """Clear the current authentication session."""

        self.current_user_id = None

        self.current_username = None

        self.encryption_key = None

    # ==========================================
    # CHECK LOGIN STATUS
    # ==========================================

    def is_logged_in(self):
        """Return whether a valid session exists."""

        return (
            self.current_user_id is not None
            and self.encryption_key is not None
        )

    # ==========================================
    # GET CURRENT USER ID
    # ==========================================

    def get_current_user(self):
        """Return the authenticated user's ID."""

        if not self.is_logged_in():
            raise PermissionError("Please log in first.")

        return self.current_user_id

    # ==========================================
    # GET CURRENT USERNAME
    # ==========================================

    def get_current_username(self):
        """Return the authenticated username."""

        if not self.is_logged_in():
            raise PermissionError("Please log in first.")

        return self.current_username

    # ==========================================
    # GET SESSION ENCRYPTION KEY
    # ==========================================

    def get_encryption_key(self):
        """Return the current session encryption key."""

        if not self.is_logged_in():
            raise PermissionError("Please log in first.")

        return self.encryption_key