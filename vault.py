import json
import secrets
import string

import database
import security


class VaultManager:

    def __init__(self, auth_manager):
        """Initialize the password vault manager."""

        self.auth = auth_manager

    # ==========================================
    # AUTHENTICATION CHECK
    # ==========================================

    def require_login(self):
        """Ensure that the user is authenticated."""

        if not self.auth.is_logged_in():
            raise PermissionError("Please log in first.")

    # ==========================================
    # INPUT VALIDATION
    # ==========================================

    def validate_credential(self, website, username, password):
        """Validate credential input."""

        if not website.strip():
            raise ValueError("Website is required.")

        if not username.strip():
            raise ValueError("Username is required.")

        if not password:
            raise ValueError("Password is required.")

    # ==========================================
    # ADD PASSWORD
    # ==========================================

    def add_password(self, website, username, password, notes=""):
        """Add a new encrypted credential."""

        self.require_login()

        self.validate_credential(
            website,
            username,
            password
        )

        user_id = self.auth.get_current_user()

        encryption_key = self.auth.get_encryption_key()

        credential = {
            "website": website.strip(),
            "username": username.strip(),
            "password": password,
            "notes": notes
        }

        json_data = json.dumps(credential).encode("utf-8")

        encrypted_data = security.encrypt_data(
            json_data,
            encryption_key
        )

        credential_id = database.add_credential(
            user_id,
            encrypted_data
        )

        return credential_id

    # ==========================================
    # RETRIEVE ALL PASSWORDS
    # ==========================================

    def get_passwords(self):
        """Retrieve credentials for the authenticated user."""

        self.require_login()

        user_id = self.auth.get_current_user()

        encryption_key = self.auth.get_encryption_key()

        records = database.get_credentials(user_id)

        credentials = []

        for record in records:

            decrypted_data = security.decrypt_data(
                record["encrypted_data"],
                encryption_key
            )

            credential = json.loads(
                decrypted_data.decode("utf-8")
            )

            credential["credential_id"] = record["credential_id"]

            credential["created_at"] = record["created_at"]

            credential["updated_at"] = record["updated_at"]

            credentials.append(credential)

        return credentials

    # ==========================================
    # RETRIEVE SINGLE PASSWORD
    # ==========================================

    def get_password(self, credential_id):
        """Retrieve one credential belonging to the current user."""

        self.require_login()

        user_id = self.auth.get_current_user()

        encryption_key = self.auth.get_encryption_key()

        record = database.get_credential(
            user_id,
            credential_id
        )

        if record is None:
            raise ValueError("Credential not found.")

        decrypted_data = security.decrypt_data(
            record["encrypted_data"],
            encryption_key
        )

        credential = json.loads(
            decrypted_data.decode("utf-8")
        )

        credential["credential_id"] = record["credential_id"]

        credential["created_at"] = record["created_at"]

        credential["updated_at"] = record["updated_at"]

        return credential

    # ==========================================
    # UPDATE PASSWORD
    # ==========================================

    def update_password(
        self,
        credential_id,
        website,
        username,
        password,
        notes=""
    ):
        """Update an existing encrypted credential."""

        self.require_login()

        self.validate_credential(
            website,
            username,
            password
        )

        user_id = self.auth.get_current_user()

        encryption_key = self.auth.get_encryption_key()

        credential = {
            "website": website.strip(),
            "username": username.strip(),
            "password": password,
            "notes": notes
        }

        json_data = json.dumps(credential).encode("utf-8")

        encrypted_data = security.encrypt_data(
            json_data,
            encryption_key
        )

        updated = database.update_credential(
            user_id,
            credential_id,
            encrypted_data
        )

        if not updated:
            raise ValueError(
                "Credential not found or update unsuccessful."
            )

        return True

    # ==========================================
    # DELETE PASSWORD
    # ==========================================

    def delete_password(self, credential_id):
        """Delete a saved credential."""

        self.require_login()

        user_id = self.auth.get_current_user()

        deleted = database.delete_credential(
            user_id,
            credential_id
        )

        if not deleted:
            raise ValueError(
                "Credential not found or deletion unsuccessful."
            )

        return True

    # ==========================================
    # SEARCH PASSWORDS
    # ==========================================

    def search_passwords(self, keyword):
        """Search saved credentials."""

        self.require_login()

        keyword = keyword.strip().lower()

        credentials = self.get_passwords()

        return [
            credential
            for credential in credentials
            if keyword in credential["website"].lower()
            or keyword in credential["username"].lower()
        ]

    # ==========================================
    # COUNT SAVED CREDENTIALS
    # ==========================================

    def count_passwords(self):
        """Return the number of saved credentials."""

        self.require_login()

        return len(self.get_passwords())

    # ==========================================
    # RANDOM PASSWORD GENERATOR
    # ==========================================

    @staticmethod
    def generate_password(length=16):
        """Generate a cryptographically random password."""

        if not isinstance(length, int) or not 12 <= length <= 128:
            raise ValueError(
                "Password length must be between 12 and 128."
            )

        alphabet = (
            string.ascii_letters
            + string.digits
            + string.punctuation
        )

        return "".join(
            secrets.choice(alphabet)
            for _ in range(length)
        )