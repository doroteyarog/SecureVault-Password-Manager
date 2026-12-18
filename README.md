# SecureVault – Desktop Password Manager

## Project Information

- Module: CPU5005-20 Software Engineering
- Assessment: Assessment 2 – Virtual Project
- University: Bath Spa University
- Marker: T Bragg
- Application Name: SecureVault
- Development Language: Python
- Development Environment: Visual Studio Code

## Group Members

- Doroteya Rogers
- Krystian Paszkowski
- Ion Papanaga
- Shakiratu Opeyemi Akinleye
- Florin

## 1. Project Overview

SecureVault is a desktop-based password manager designed
to store and manage user credentials locally.

The application uses a Tkinter graphical user interface,
SQLite database storage, password-based key derivation
and authenticated encryption.

The project focuses on software engineering, project
management, teamwork, security and quality assurance.

## 2. Application Features

- User account registration
- Master password authentication
- Secure logout
- Add new credentials
- View saved credentials
- Edit existing credentials
- Delete credentials
- Search saved credentials
- Random password generation
- Show and hide passwords
- Encrypted credential storage
- Local database persistence
- User-specific credential access
- Input validation and error handling

## 3. Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Application development |
| Tkinter | Desktop graphical interface |
| SQLite | Local database |
| Fernet | Authenticated encryption |
| PBKDF2-HMAC-SHA256 | Password-based key derivation |
| Hashlib | Cryptographic operations |
| Secrets | Random password generation |
| Unittest | Automated testing |
| VS Code | Development environment |
| GitHub | Version control |
| Microsoft Teams | Team collaboration |

## 4. Project Structure

```text
SecureVault/
├── main.py
├── database.py
├── security.py
├── auth.py
├── vault.py
├── gui.py
├── requirements.txt
├── README.md
├── .gitignore
├── data/
│   └── vault.db
└── tests/
    ├── test_auth.py
    ├── test_security.py
    └── test_vault.py
```

## 5. System Requirements

- Python 3
- Windows desktop environment
- Tkinter support
- Cryptography Python package
- Visual Studio Code (for development)

## 6. Installation Instructions

### Step 1: Open the project folder

Open the SecureVault folder in Visual Studio Code.

### Step 2: Create a virtual environment

```powershell
python -m venv .venv
```

### Step 3: Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### Step 5: Initialise the database

```powershell
python database.py
```

### Step 6: Run the application

```powershell
python main.py
```

## 7. User Guide

### 7.1 Create an Account

1. Open SecureVault.
2. Select Create New Account.
3. Enter a unique username.
4. Enter a master password of at least 15 characters.
5. Confirm the master password.
6. Click Register.

### 7.2 Login

1. Enter the registered username.
2. Enter the master password.
3. Click Login.

### 7.3 Add a Credential

1. Select Add New from the dashboard.
2. Enter the website or application name.
3. Enter the username or email address.
4. Enter a password.
5. Add optional notes.
6. Click Save Credential.

### 7.4 View a Password

1. Select a credential from the dashboard.
2. Click View Password.
3. Select Show Password to reveal the password.

### 7.5 Edit a Credential

1. Select an existing credential.
2. Click Edit.
3. Modify the required information.
4. Click Update Credential.

### 7.6 Delete a Credential

1. Select a credential.
2. Click Delete.
3. Confirm the deletion.

### 7.7 Generate a Password

Select Generate Password within the credential form
to create a random 16-character password.

### 7.8 Search Credentials

Enter a website or username into the search field
and select Search.

### 7.9 Logout

Select Logout to terminate the authenticated session
and return to the login screen.

## 8. Security Design

SecureVault incorporates the following security controls:

- Random 16-byte cryptographic salts.
- PBKDF2-HMAC-SHA256 with 600,000 iterations.
- Separate authentication and encryption material.
- Fernet authenticated encryption.
- Parameterised SQL queries.
- User-specific credential retrieval.
- Masked password fields.
- Session termination on logout.

Master passwords are not intentionally stored in
plaintext. Credential information is encrypted before
being written to the database.

## 9. Software Testing

The project contains three automated testing modules.

| Test Module | Planned Tests |
|-------------|--------------:|
| test_security.py | 12 |
| test_auth.py | 10 |
| test_vault.py | 10 |
| Total | 32 |

Run all automated tests using:

```powershell
python -m unittest discover -s tests -v
```

Run individual test modules using:

```powershell
python -m unittest discover -s tests -p "test_security.py" -v
```

```powershell
python -m unittest discover -s tests -p "test_auth.py" -v
```

```powershell
python -m unittest discover -s tests -p "test_vault.py" -v
```

Record actual test results in the project testing
documentation.

## 10. Project Management

Project management documentation should include:

- Project Initiation Document
- Functional and non-functional requirements
- User stories and acceptance criteria
- Gantt charts
- Sprint planning and review records
- Risk register
- System design diagrams
- Testing documentation
- Meeting minutes
- GitHub contribution records

## 11. Current Limitations

- Desktop-based application only.
- No browser integration.
- No cloud synchronisation.
- No multi-factor authentication.
- No automatic inactivity locking.
- No master password recovery mechanism.
- No independent professional security audit.

The application is an educational prototype and should
not be used to store real or highly sensitive credentials.

## 12. Future Improvements

Potential improvements, subject to client approval:

- Automatic vault locking.
- Encrypted backup and restoration.
- Improved accessibility.
- Configurable password generation.
- Additional security and integration testing.

## 13. GitHub Repository

Repository URL: [Insert actual GitHub repository link]

## 14. AI Usage Declaration

[Insert an accurate declaration of AI assistance used
during development and error checking, following
lecturer guidance.]

## 15. Academic Purpose

Developed for CPU5005-20 Software Engineering,
Assessment 2: Virtual Project, Bath Spa University.

This application is intended for educational purposes.