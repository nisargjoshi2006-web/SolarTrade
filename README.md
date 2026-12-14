
# ☀️ SolarTrade

### Intelligent Peer-to-Peer Solar Energy Trading and Management System

SolarTrade is a software platform designed to enable efficient,
transparent and intelligent peer-to-peer renewable energy trading
between solar energy producers and consumers.

The system aims to integrate virtual smart meters, energy trading,
smart billing, carbon credit management, energy forecasting,
anomaly detection and renewable energy analytics into a unified
platform.

## 📌 Project Status

**Current Phase:** Frontend Development

The initial backend infrastructure, database connectivity,
authentication, session management and role-based authorization
have been implemented.

The energy trading and intelligent energy management modules
are currently planned for subsequent development phases.

## 🎯 Project Objectives

- Enable peer-to-peer solar energy trading.
- Allow prosumers to sell surplus renewable energy.
- Allow consumers to purchase renewable energy.
- Monitor energy generation and consumption.
- Implement double-auction-based energy trading.
- Provide transparent billing and virtual wallet management.
- Encourage renewable energy usage through carbon credits.
- Forecast solar generation and electricity demand.
- Detect abnormal energy consumption patterns.
- Optimize electricity usage through appliance scheduling.
- Maintain secure and transparent transaction records.

## 👥 User Roles

| Role | Responsibilities |
|------|------------------|
| Prosumer | Generate and sell surplus solar energy |
| Consumer | Purchase energy and monitor consumption |
| Administrator | Manage users, transactions and complaints |
| Auditor | Verify transactions, audit logs and carbon credits |

## ✅ Implemented Features

### 1. Backend Infrastructure

- Flask-based REST API architecture
- Modular Flask Blueprints
- MySQL database connectivity
- Python virtual environment
- Environment variable configuration
- Dependency management
- Git and GitHub version control
- Backend health monitoring endpoint

### 2. User Authentication

- User registration
- Duplicate email detection
- Password validation
- Secure password hashing using Werkzeug
- User login and credential verification
- Inactive account validation
- Automatic virtual wallet creation
- Public registration restricted to consumers and prosumers

### 3. Session Management

- Flask signed-cookie sessions
- Secure secret key configuration
- HTTP-only session cookies
- SameSite cookie configuration
- Two-hour permanent session lifetime
- Current user profile retrieval
- User logout
- Unauthorized access prevention

### 4. Role-Based Access Control (RBAC)

- Reusable login-required decorator
- Reusable role-required decorator
- Database-based role verification
- Active account verification
- Protected dashboard endpoints
- Unauthorized role access prevention
- HTTP 401 and HTTP 403 error handling

### 5. Database Management

The initial MySQL database contains:

| Table | Purpose |
|-------|---------|
| users | Stores user information, credentials and roles |
| wallets | Stores user wallet balances |

Wallets are automatically created during user registration.

## 🛠️ Technology Stack

| Component | Technology |
|-----------|------------|
| Programming Language | Python 3.13 |
| Backend Framework | Flask |
| Database | MySQL 8.0 |
| Database Connector | MySQL Connector/Python |
| Password Hashing | Werkzeug |
| Environment Management | python-dotenv |
| API Testing | PowerShell Invoke-RestMethod |
| Development Environment | Cursor |
| Version Control | Git and GitHub |
| Frontend (Planned) | HTML5, CSS3, JavaScript |
| Visualization (Planned) | Chart.js |
| Weather Integration (Planned) | Open-Meteo API |
| Machine Learning (Planned) | Python-based ML libraries |

## 🏗️ System Architecture

The application follows a modular, layered architecture.

```text
                 User Interface
              HTML / CSS / JavaScript
                    (Planned)
                        |
                        v
                 Flask REST API
                        |
                        v
          Authentication and Authorization
                        |
                        v
               Application Modules
                    (Planned)
                        |
                        v
                 MySQL Database
```

## 📂 Current Project Structure

```text
SolarTrade/
|
|-- docs/
|
|-- routes/
|   |-- __init__.py
|   |-- auth.py
|   |-- dashboard.py
|
|-- utils/
|   |-- __init__.py
|   |-- decorators.py
|
|-- app.py
|-- database.py
|-- requirements.txt
|-- .gitignore
|-- README.md
|
|-- .env                 # Local only, ignored by Git
|-- .venv/               # Local only, ignored by Git
```

## 🔌 Implemented API Endpoints

### Authentication APIs

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /api/auth/register | Register a new user |
| POST | /api/auth/login | Authenticate a user |
| GET | /api/auth/me | Retrieve current user profile |
| POST | /api/auth/logout | Clear the current login session |

### Dashboard APIs

| Method | Endpoint | Access |
|--------|----------|--------|
| GET | /api/dashboard/ | Authenticated users |
| GET | /api/dashboard/prosumer | Prosumer only |
| GET | /api/dashboard/consumer | Consumer only |
| GET | /api/dashboard/admin | Administrator only |
| GET | /api/dashboard/auditor | Auditor only |

The dashboard APIs currently provide role-protected prototype
responses. Complete dashboard functionalities will be implemented
during subsequent development phases.

### System APIs

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Application home |
| GET | /api/health | Backend health status |

## 🔒 Security Features

- Passwords are stored as hashes rather than plaintext.
- Parameterized SQL queries are used for database operations.
- Database credentials are stored in environment variables.
- Secret keys are excluded from version control.
- User sessions are verified before accessing protected APIs.
- User roles are retrieved directly from the database.
- Privileged roles cannot be selected during public registration.
- Inactive accounts are prevented from accessing protected APIs.
- Unauthorized users receive appropriate HTTP error responses.

Production security improvements, including HTTPS, CSRF protection,
rate limiting and stronger session revocation, remain planned.

## 🧪 Testing and Validation

| Test Case | Status |
|-----------|--------|
| MySQL database connectivity | Passed |
| User registration | Passed |
| Automatic wallet creation | Passed |
| Password hashing | Passed |
| Valid login credentials | Passed |
| Invalid login credentials | Passed |
| Session creation | Implemented |
| User profile retrieval | Implemented |
| Logout | Passed |
| Profile access after logout | Passed |
| RBAC decorator import | Passed |
| Dashboard API registration | Passed |
| Prosumer accessing consumer dashboard | Denied as expected |
| Complete multi-role permission testing | Pending |

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/nisargjoshi2006-web/SolarTrade.git
cd SolarTrade
```

### 2. Create a Virtual Environment

```powershell
python -m venv .venv
```

### 3. Activate the Virtual Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure MySQL

Install MySQL Server and create a database named:

```sql
CREATE DATABASE IF NOT EXISTS solartrade;
```

The users and wallets tables must also be created using the
project database schema.

A version-controlled database initialization script is planned
to simplify installation on other systems.

### 6. Configure Environment Variables

Create a local `.env` file:

```env
DB_HOST=127.0.0.1
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=solartrade
SECRET_KEY=your_generated_secret_key
```

Generate a secure secret key using:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Never commit the actual `.env` file to GitHub.

### 7. Run the Application

```bash
python app.py
```

The local development server will be available at:

```text
http://127.0.0.1:5001
```

### 8. Check Backend Health

```text
http://127.0.0.1:5001/api/health
```

Expected response:

```json
{
  "status": "ok",
  "service": "SolarTrade",
  "message": "Backend is running"
}
```

## 📋 Development Roadmap

### Phase 1: Project Planning and Design

- [x] Project topic selection
- [x] Problem identification
- [x] Functional requirement identification
- [x] System architecture
- [x] Use case diagram
- [x] GitHub repository setup

### Phase 2: Development Environment

- [x] Python installation
- [x] Flask configuration
- [x] MySQL installation
- [x] Virtual environment setup
- [x] Database connectivity
- [x] Environment variable configuration

### Phase 3: Authentication and Authorization

- [x] User registration
- [x] Password hashing
- [x] Automatic wallet creation
- [x] User login
- [x] Session management implementation
- [x] User profile API
- [x] Logout API
- [x] RBAC decorators
- [x] Protected dashboard APIs
- [ ] Complete multi-role testing
- [ ] Production security hardening

### Phase 4: Frontend Development

- [ ] Responsive landing page
- [ ] Login page
- [ ] Registration page
- [ ] Prosumer dashboard
- [ ] Consumer dashboard
- [ ] Administrator dashboard
- [ ] Auditor dashboard
- [ ] Interactive charts and analytics

### Phase 5: Virtual Smart Meter

- [ ] Virtual smart meter simulation
- [ ] Solar generation monitoring
- [ ] Energy consumption monitoring
- [ ] Surplus energy calculation
- [ ] Energy usage history

### Phase 6: P2P Energy Trading

- [ ] Energy buy and sell orders
- [ ] Double auction mechanism
- [ ] Automatic order matching
- [ ] Dynamic energy pricing
- [ ] Transaction history

### Phase 7: Wallet and Smart Billing

- [x] Initial wallet creation
- [ ] Virtual wallet recharge
- [ ] Energy payment processing
- [ ] Automatic billing
- [ ] Transaction receipts
- [ ] Wallet transaction history

### Phase 8: Carbon Credit Management

- [ ] Carbon emission reduction calculation
- [ ] Carbon credit allocation
- [ ] Environmental impact reports
- [ ] Carbon credit verification

### Phase 9: Intelligent Energy Management

- [ ] Weather API integration
- [ ] Solar generation forecasting
- [ ] Electricity demand forecasting
- [ ] Anomaly detection
- [ ] Appliance scheduling
- [ ] Energy optimization recommendations

### Phase 10: Administration and Auditing

- [ ] User management
- [ ] Transaction monitoring
- [ ] Complaint management
- [ ] Audit logs
- [ ] Compliance reports
- [ ] System analytics

### Phase 11: Final Testing and Deployment

- [ ] Database initialization script
- [ ] Unit testing
- [ ] Integration testing
- [ ] Security testing
- [ ] Performance testing
- [ ] Deployment
- [ ] Final project documentation

## 🌱 Expected Benefits

- Increased utilization of renewable energy.
- Reduced dependency on conventional electricity sources.
- Transparent local energy trading.
- Improved energy consumption awareness.
- Incentives for sustainable electricity generation.
- Intelligent energy planning and management.

## 👨‍💻 Developer

**Name:** Nisargkumar Joshi

**Registration Number:** 25BCE0594

**Programme:** B.Tech Computer Science and Engineering

**Institution:** Vellore Institute of Technology, Vellore

**Project Type:** Individual Software Engineering Lab Project

**GitHub:** https://github.com/nisargjoshi2006-web

## 📢 Project Note

SolarTrade is currently under active development as an academic
software engineering project.

The current implementation focuses on establishing the secure
backend foundation. Renewable energy trading, virtual smart meters,
intelligent forecasting and other advanced modules will be
implemented incrementally.

---

**SolarTrade — Empowering a Smarter and Greener Energy Future.**
## Latest Development Progress

### Phase 6 — Frontend and Authentication Integration

- Responsive landing page with a dark green renewable energy theme.
- Login and registration page development.
- HTML, CSS and JavaScript integration.
- Flask REST API integration using JavaScript Fetch API.
- Password visibility toggle and password strength indicator.
- Client-side registration validation.
- Session-based authentication.
- Role-based access control (RBAC).
- Automatic virtual wallet creation upon registration.
- Successful user login and MySQL wallet verification.
- Interactive Prosumer and Consumer account selection.

### Phase 7 — Dashboard Development (In Progress)

Completed:
- Dashboard HTML structure.
- Protected Flask dashboard route.
- Sidebar navigation structure.
- Energy statistics cards.
- Account overview section.
- Wallet balance placeholder.
- Energy chart container.
- Recent transactions table.
- Separate dashboard CSS and JavaScript files.

Upcoming:
- Dashboard CSS styling and responsive layout.
- Dynamic user profile integration.
- Real-time wallet balance retrieval.
- Role-based dashboard content.
- Automatic dashboard redirection after login.
- Logout button integration.
- Chart.js integration.
- Virtual smart meter simulation.
- Peer-to-peer energy trading.
- Double auction mechanism.
- Carbon credit tracking.
- AI forecasting and anomaly detection.
- Weather API integration.

### Current Project Status

Authentication and registration functionality have been implemented, and user account and wallet creation have been verified in MySQL. Dashboard frontend development is currently in progress. Further authentication security and validation testing remains pending.