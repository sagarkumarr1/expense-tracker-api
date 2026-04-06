# 💸 Expense Tracker API

A secure and scalable REST API for tracking personal expenses — built with Django REST Framework, JWT Authentication, and PostgreSQL.

---

## 🚀 Features

- 🔐 User Registration & Login with JWT Authentication
- 💰 Full CRUD for personal expenses (Create, Read, Update, Delete)
- 👤 User-specific data — every user sees only their own expenses
- 🗃️ PostgreSQL database integration
- 🧪 Tested with Postman

---

## 🛠️ Tech Stack

| Technology | Usage |
|---|---|
| Python | Core language |
| Django | Web framework |
| Django REST Framework | API development |
| SimpleJWT | JWT Authentication |
| PostgreSQL | Database |
| Postman | API testing |

---

## 📁 Project Structure

```
expense-tracker-api/
├── core/
│   ├── settings.py
│   └── urls.py
├── accounts/
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
├── expenses/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
├── manage.py
├── .env
└── requirements.txt
```

---

## ⚙️ Local Setup

### 1. Clone the repository
```bash
git clone https://github.com/sagarkumarr1/expense-tracker-api.git
cd expense-tracker-api
```

### 2. Create Virtual environment
```bash
python -m venv env

# Windows
env\Scripts\activate

# Mac/Linux
source env/bin/activate
```

### 3. install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Create `.env` file
```env
SECRET_KEY=your-secret-key
DEBUG=True
DB_NAME=expense_tracker
DB_USER=your_db_user
DB_PASSWORD=your_db_password
DB_HOST=localhost
DB_PORT=5432
```

### 5. Database migrate 
```bash
python manage.py migrate
```

### 6. Run Server
```bash
python manage.py runserver
```

---

## 📡 API Endpoints

### Auth Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/auth/register/` | New user register|
| POST | `/api/auth/login/` | For Login , For token  |
| POST | `/api/auth/refresh/` | Access token refresh |

### Expense Endpoints (🔐 JWT Required)

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/expenses/` | See all expenses here |
| POST | `/api/expenses/` | Add new expense |
| GET | `/api/expenses/<id>/` | Ek expense see |
| PUT | `/api/expenses/<id>/` | Expense update |
| DELETE | `/api/expenses/<id>/` | Expense delete  |

