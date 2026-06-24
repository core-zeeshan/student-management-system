# 🎓 Student Management API

A RESTful API built using FastAPI and PostgreSQL for managing student records.

## 🚀 Features

- Create a Student
- Get Student by ID
- Update Student Grade
- Delete Student
- Email Validation
- Duplicate Email Check
- PostgreSQL Database Integration
- SQLAlchemy ORM
- Pydantic Data Validation

## 🛠️ Tech Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic


## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/student-management-api.git
cd student-management-api
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file:

```env
DATABASE_URL=postgresql://username:password@localhost/student_db
```

### Run Application

```bash
uvicorn main:app --reload
```

## 📌 API Endpoints

### Create Student

```http
POST /students/
```

### Get Student

```http
GET /students/{student_id}
```

### Update Grade

```http
PATCH /students/{student_id}
```

### Delete Student

```http
DELETE /students/{student_id}
```

## 📖 API Documentation

After running the server:

```text
http://127.0.0.1:8000/docs
```

## 📸 Screenshots

Add screenshots of Swagger UI here.

## 👨‍💻 Author

Zeeshan Anwar

GitHub: https://github.com/core-zeeshan
LinkedIn: https://www.linkedin.com/in/zeeshan-anwar-527ba037b/
