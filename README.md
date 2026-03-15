# Online Learning Portal (Django MVT + MySQL)

**Features**
- Courses
- Lessons (inside each course)
- Enrollments (user enrolls into a course)
- Admin panel to add courses/lessons
- MySQL database configuration via `.env`

## 1) Setup (Windows)

### A) Create and activate venv
```bat
python -m venv venv
venv\Scriptsctivate
```

### B) Install dependencies
```bat
pip install -r requirements.txt
```

## 2) MySQL setup

Run in MySQL:
```sql
CREATE DATABASE online_learning_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

CREATE USER 'learning_user'@'localhost' IDENTIFIED BY 'StrongPassword123!';
GRANT ALL PRIVILEGES ON online_learning_db.* TO 'learning_user'@'localhost';
FLUSH PRIVILEGES;
```

## 3) Configure env

Copy `.env.example` to `.env` and update values:
```bat
copy .env.example .env
```

## 4) Migrate + create admin

```bat
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

## 5) Run server
```bat
python manage.py runserver
```

URLs:
- Courses: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/
- Login: http://127.0.0.1:8000/accounts/login/

## 6) Add demo data

1. Go to **Admin**
2. Add a **Course**
3. Add **Lessons** inside the Course (inline)
4. Login on UI and enroll

## SQL scripts

Custom app tables: `sql/custom_tables.sql`
> Tip: Django creates tables automatically using migrations. The SQL file is only for submission/reference.
