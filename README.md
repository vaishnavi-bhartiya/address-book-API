# Address Book API (FastAPI)

## 📌 Goal
A minimal API built with **FastAPI** to demonstrate Python3 skills.  
It allows users to **create, update, delete, and query addresses** stored in an SQLite database.

---

## ⚙️ Features
- CRUD operations for addresses
- Validation of latitude/longitude
- Query addresses within a given distance using Haversine formula
- SQLite database persistence
- Interactive API docs via Swagger (`/docs`)

---

## 🛠️ Tech Stack
- **FastAPI** (API framework)
- **SQLAlchemy** (ORM)
- **SQLite** (database)
- **Pydantic** (validation)

---

## ▶️ How to Run

Clone the repository:
```bash
git clone https://github.com/vaishnavi-bhartiya/address-book-API.git
cd address-book-API
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
uvicorn app.main:app --reload
```
Access API docs:

Swagger UI → http://127.0.0.1:8000/docs
ReDoc → http://127.0.0.1:8000/redoc

---

## 📂 Project Structure:
app/
 ├── main.py        # FastAPI entry point
 ├── models.py      # SQLAlchemy models
 ├── schemas.py     # Pydantic schemas
 ├── crud.py        # CRUD operations
 ├── database.py    # DB connection
requirements.txt
README.md
.gitignore

---

## 👩‍💻 Author
Vaishnavi Bhartiya  
📍 Based in Noida / Mirzapur
🔹 Skilled in SQL, Python, FastAPI, and Power BI
🔹 Focused on data workflows, automation
🔹 Passionate about building clean, modular, and professional codebases
