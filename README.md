# 🛫 Travel Booking System (Django + MySQL)

A simple **Travel Booking Web Application** built with **Django, Bootstrap, and MySQL**.  
Users can register, login, browse available travels, make bookings, manage their profile, and cancel bookings.

---

## 🚀 Features
- 🔐 User authentication (Register, Login, Logout, Profile Update)  
- 🚌 Browse travel options  
- 📑 Book travels (with seat availability check)  
- ❌ Cancel bookings (restores seats to availability)  
- 👤 Manage user profile  
- 🎨 Clean UI with Bootstrap 5  

---

## ⚙️ Tech Stack
- **Backend**: Django (Python)  
- **Frontend**: Bootstrap 5, HTML, CSS  
- **Database**: MySQL  
- **Authentication**: Django built-in `User` model  

---

## 📂 Project Structure
```
Travel_Booking/
├── travel/ # App for managing travel options
├── booking/ # App for handling bookings
├── users/ # App for authentication & profile
├── templates/ # HTML templates
├── manage.py # Django project runner
└── requirements.txt # Dependencies
```

yaml

---

## 🔧 Installation & Setup

### 1️⃣ Clone the repository
```bash
git clone https://github.com/sarveshja/Travel_Booking.git
cd Travel_Booking
2️⃣ Create a virtual environment
bash
python -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate      # On Windows
3️⃣ Install dependencies
bash
pip install -r requirements.txt
(Make sure you have Django, mysqlclient, and python-dotenv if you use env variables)

4️⃣ Configure MySQL Database
Create a database in MySQL:

sql
CREATE DATABASE travel_booking;
Update your settings.py:

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'travel_booking',
        'USER': 'your_mysql_user',
        'PASSWORD': 'your_mysql_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
5️⃣ Run Migrations
bash
python manage.py makemigrations
python manage.py migrate
6️⃣ Create Superuser
bash
python manage.py createsuperuser
7️⃣ Run Server
bash
python manage.py runserver
Visit: http://127.0.0.1:8000/
