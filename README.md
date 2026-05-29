# Automated Scheduled Email System with Django, Celery, and Redis

Sending automated emails — like daily digests or weekly newsletters — is a common requirement for modern web applications. In this project, we built a complete scheduled email system using **Django**, **Celery**, **Celery Beat**, and **Redis**. 

## Setup Instructions

### Prerequisites
1. Python installed.
2. [Redis](https://redis.io/) running locally (or via Docker: `docker run -d -p 6379:6379 --name redis redis:alpine`).

### Step 1: Install Dependencies
Create a virtual environment and install the required packages:
```bash
pip install -r requirements.txt
```

### Step 2: Configure Environment Variables
Inside the `celeryapp/` directory (or wherever you placed your config), create a `.env` file with your sensitive credentials. **Do not commit this file to Git.**

```env
SECRET_KEY=your_django_secret_key_here
EMAIL_HOST_USER=your_email@gmail.com
EMAIL_HOST_PASSWORD=your_app_password_here
```

### Step 3: Run Migrations and Seed Database
Apply the Django migrations to create the needed tables, and optionally seed the database with fake users to test the email sending task.

```bash
python manage.py migrate
python manage.py seed_fake_users
```

### Step 4: Start the Services
To run the full infrastructure, you will need to start three distinct processes in separate terminal windows:

**1. Run the Django Server:**
```bash
python manage.py runserver
```

**2. Run the Celery Worker:**
```bash
python -m celery -A mailceleryproject worker -l info --pool=solo
```

**3. Run the Celery Beat Scheduler:**
```bash
python -m celery -A mailceleryproject beat -l info
```

## Features
* Uses `django-celery-beat` for dynamic database-backed scheduling.
* Automates emails and records the delivery status (success/failure) via an `EmailLog` model.
* Protects sensitive data using `python-dotenv`.
* Exposes a management command `seed_fake_users` to populate the `auth_user` table.