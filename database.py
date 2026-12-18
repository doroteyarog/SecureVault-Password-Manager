import sqlite3
from pathlib import Path


# ==========================================
# DATABASE CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "vault.db"


# ==========================================
# DATABASE CONNECTION
# ==========================================

def get_connection():
    """Establish a connection to the SQLite database."""

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DB_PATH)

    connection.row_factory = sqlite3.Row

    connection.execute("PRAGMA foreign_keys = ON")

    return connection


# ==========================================
# DATABASE INITIALISATION
# ==========================================

def initialize_database():
    """Create the required database tables."""

    connection = get_connection()

    try:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash BLOB NOT NULL,
                salt BLOB NOT NULL,
                kdf_iterations INTEGER NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS credentials (
                credential_id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                encrypted_data BLOB NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY (user_id)
                    REFERENCES users(user_id)
                    ON DELETE CASCADE
            )
        """)

        connection.execute("""
            CREATE INDEX IF NOT EXISTS idx_credentials_user
            ON credentials(user_id)
        """)

        connection.commit()

        print("Database initialized successfully.")

    except sqlite3.Error:

        connection.rollback()

        raise

    finally:

        connection.close()


# ==========================================
# CREATE USER
# ==========================================

def create_user(username, password_hash, salt, kdf_iterations):
    """Create a new user account."""

    connection = get_connection()

    try:

        cursor = connection.execute("""
            INSERT INTO users (
                username,
                password_hash,
                salt,
                kdf_iterations
            )
            VALUES (?, ?, ?, ?)
        """, (
            username,
            password_hash,
            salt,
            kdf_iterations
        ))

        connection.commit()

        return cursor.lastrowid

    except sqlite3.Error:

        connection.rollback()

        raise

    finally:

        connection.close()


# ==========================================
# RETRIEVE USER
# ==========================================

def get_user(username):
    """Retrieve a user by username."""

    connection = get_connection()

    try:

        cursor = connection.execute("""
            SELECT *
            FROM users
            WHERE username = ?
        """, (username,))

        return cursor.fetchone()

    finally:

        connection.close()


# ==========================================
# RETRIEVE USER BY ID
# ==========================================

def get_user_by_id(user_id):
    """Retrieve a user by their unique ID."""

    connection = get_connection()

    try:

        cursor = connection.execute("""
            SELECT *
            FROM users
            WHERE user_id = ?
        """, (user_id,))

        return cursor.fetchone()

    finally:

        connection.close()


# ==========================================
# CHECK USERNAME EXISTS
# ==========================================

def user_exists(username):
    """Check whether a username already exists."""

    return get_user(username) is not None


# ==========================================
# ADD ENCRYPTED CREDENTIAL
# ==========================================

def add_credential(user_id, encrypted_data):
    """Store an encrypted credential in the database."""

    connection = get_connection()

    try:

        cursor = connection.execute("""
            INSERT INTO credentials (
                user_id,
                encrypted_data
            )
            VALUES (?, ?)
        """, (
            user_id,
            encrypted_data
        ))

        connection.commit()

        return cursor.lastrowid

    except sqlite3.Error:

        connection.rollback()

        raise

    finally:

        connection.close()


# ==========================================
# RETRIEVE ALL USER CREDENTIALS
# ==========================================

def get_credentials(user_id):
    """Retrieve all credentials belonging to a user."""

    connection = get_connection()

    try:

        cursor = connection.execute("""
            SELECT
                credential_id,
                user_id,
                encrypted_data,
                created_at,
                updated_at
            FROM credentials
            WHERE user_id = ?
            ORDER BY credential_id DESC
        """, (user_id,))

        return cursor.fetchall()

    finally:

        connection.close()


# ==========================================
# RETRIEVE SINGLE CREDENTIAL
# ==========================================

def get_credential(user_id, credential_id):
    """Retrieve a specific credential owned by a user."""

    connection = get_connection()

    try:

        cursor = connection.execute("""
            SELECT
                credential_id,
                user_id,
                encrypted_data,
                created_at,
                updated_at
            FROM credentials
            WHERE user_id = ?
            AND credential_id = ?
        """, (
            user_id,
            credential_id
        ))

        return cursor.fetchone()

    finally:

        connection.close()


# ==========================================
# UPDATE ENCRYPTED CREDENTIAL
# ==========================================

def update_credential(user_id, credential_id, encrypted_data):
    """Update an encrypted credential belonging to a user."""

    connection = get_connection()

    try:

        cursor = connection.execute("""
            UPDATE credentials
            SET encrypted_data = ?,
                updated_at = CURRENT_TIMESTAMP
            WHERE user_id = ?
            AND credential_id = ?
        """, (
            encrypted_data,
            user_id,
            credential_id
        ))

        connection.commit()

        return cursor.rowcount > 0

    except sqlite3.Error:

        connection.rollback()

        raise

    finally:

        connection.close()


# ==========================================
# DELETE CREDENTIAL
# ==========================================

def delete_credential(user_id, credential_id):
    """Delete a credential belonging to a user."""

    connection = get_connection()

    try:

        cursor = connection.execute("""
            DELETE FROM credentials
            WHERE user_id = ?
            AND credential_id = ?
        """, (
            user_id,
            credential_id
        ))

        connection.commit()

        return cursor.rowcount > 0

    except sqlite3.Error:

        connection.rollback()

        raise

    finally:

        connection.close()


# ==========================================
# COUNT USER CREDENTIALS
# ==========================================

def count_credentials(user_id):
    """Count the credentials belonging to a user."""

    connection = get_connection()

    try:

        cursor = connection.execute("""
            SELECT COUNT(*) AS total
            FROM credentials
            WHERE user_id = ?
        """, (user_id,))

        result = cursor.fetchone()

        return result["total"]

    finally:

        connection.close()


# ==========================================
# CHECK DATABASE CONNECTION
# ==========================================

def check_database():
    """Check whether the database is accessible."""

    connection = None

    try:

        connection = get_connection()

        connection.execute("SELECT 1")

        return True

    except sqlite3.Error:

        return False

    finally:

        if connection is not None:

            connection.close()


# ==========================================
# MAIN EXECUTION
# ==========================================

if __name__ == "__main__":

    initialize_database()

    if check_database():

        print("Database connection successful.")

        print(f"Database location: {DB_PATH}")

    else:

        print("Database connection failed.")