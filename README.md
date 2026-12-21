
# EventHub

Event Management and Registration System

## Project Overview

EventHub is a web-based application designed to simplify the management of university workshops, seminars and student activities. It allows participants to discover and register for events, while organizers can create events and manage registrations.

## Team Members

- Ema Çaushaj
- Klara Likaxhiu

## Course

Software Engineering – Fall 2026  
University of New York Tirana

## Features

### Implemented

- Responsive homepage and navigation
- User registration and login
- Participant and organizer account roles
- Secure password hashing
- Server-side input validation
- Duplicate email prevention
- Session management and logout
- CSRF protection
- Authentication error and success messages
- SQLite database schema and initialization
- Automated authentication tests

### Planned

- Event creation and management
- Event browsing and search
- Event registration and cancellation
- Capacity management
- Role-based access control for event operations
- Participant dashboard
- Organizer dashboard
- Waiting list (optional)

## Technologies

- Frontend: HTML, CSS, JavaScript
- Backend: Python, Flask
- Database: SQLite
- Security: Werkzeug Security, Flask-WTF
- Testing: Python unittest
- Version Control: Git and GitHub

## Software Development Process

The project follows an Incremental and Iterative development approach.

Each increment introduces functional improvements supported by testing, documentation and peer review.

## Architecture

EventHub follows a layered architecture with a modular monolith structure.

The current implementation separates presentation templates, application logic and database access.

## Project Documentation

- [Project Progress Report](docs/EventHub_Project_Progress_Report.docx)
- [Design and Architecture Diagrams](docs/diagrams/)

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/emacaushaj/EventHub.git
cd EventHub
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

Activate the virtual environment on macOS or Linux:

```bash
source .venv/bin/activate
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the secret key

On macOS or Linux:

```bash
export SECRET_KEY="$(python -c 'import secrets; print(secrets.token_hex(32))')"
```

On Windows PowerShell:

```powershell
$env:SECRET_KEY = python -c "import secrets; print(secrets.token_hex(32))"
```

The secret key is required for session management and CSRF protection. It must not be committed to the repository.

Configure the secret key again when starting a new terminal session.

### 5. Initialize the database

```bash
python database.py
```

The SQLite database is created locally using the schema defined in `schema.sql`.

### 6. Run the application

```bash
python app.py
```

Open the following address in a web browser:

http://127.0.0.1:5000

The Flask development server is intended for local development only.

## Database

The SQLite database currently contains three main tables:

- `users`: Stores user accounts, hashed passwords and roles.
- `events`: Stores event information and organizer references.
- `registrations`: Stores participant registrations and their statuses.

Primary keys, foreign keys, unique constraints and check constraints are used to support data integrity.

Local database files are excluded from version control.

## Security

The current implementation includes:

- Password hashing using scrypt
- Parameterized SQL queries
- Server-side input validation
- Unique email constraints
- Account role validation
- CSRF protection for POST requests
- Session-based authentication
- HttpOnly session cookies
- SameSite cookie configuration
- Environment-based secret key configuration

Additional authorization controls will be implemented with the event management functionality.

## Automated Testing

The project uses Python's unittest framework and Flask's test client.

Run the authentication tests with:

```bash
python -m unittest discover -s tests -v
```

The authentication test suite uses a temporary SQLite database to avoid modifying local development data.

### Authentication Test Results

| Test Case | Result |
|---|---|
| Successful registration | Passed |
| Duplicate email rejection | Passed |
| Password mismatch validation | Passed |
| Short password rejection | Passed |
| Invalid role rejection | Passed |
| Password hashing | Passed |
| Successful login | Passed |
| Invalid credentials rejection | Passed |
| Organizer registration and login | Passed |
| Logout | Passed |
| CSRF protection | Passed |

Latest test execution: December 21, 2026.

- Total tests: 11
- Passed: 11
- Failed: 0

## Current Project Status

The requirements, UML models, architecture, component design, testing strategy and planned security measures were documented during the midterm checkpoint.

The project has now entered the implementation and testing phase.

The database foundation and authentication functionality have been implemented and tested on development branches and are subject to peer review before integration into the main branch.

The next development increment focuses on event creation, event management and role-based authorization.

## Project Management

GitHub Issues, feature branches, commits and pull requests are used to track tasks, manage changes and support team collaboration.

Changes are reviewed before being integrated into the main branch.
