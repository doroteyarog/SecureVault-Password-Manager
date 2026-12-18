import tkinter as tk

from database import initialize_database
from gui import SecureVaultApp


def main():
    """Start the SecureVault desktop application."""

    # Initialise SQLite database
    initialize_database()

    # Create the main application window
    root = tk.Tk()

    # Initialise SecureVault GUI
    app = SecureVaultApp(root)

    # Start the desktop application
    root.mainloop()


# Application entry point
if __name__ == "__main__":
    main()