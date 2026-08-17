# SEN310 Scheduler

A Django-based appointment scheduling system developed as part of the SEN310 project.

## 📋 Project Description

SEN310 Scheduler is a web-based scheduling application that allows users to manage and book appointments through a simple web interface.

The system is built using Django and provides functionality for managing appointment information, including appointment details, contact information, and scheduling.

## ✨ Features

- 📅 Appointment scheduling
- 👤 Customer/contact information
- 📧 Appointment email information
- 📱 Appointment phone information
- 🗓️ Appointment management through Django
- 🔐 Django authentication and administration
- 💾 SQLite database
- 🎨 HTML-based web interface
- 📦 Static file management with WhiteNoise
- 🚀 Deployment-ready configuration

## 🛠️ Technologies Used

- Python 3.13
- Django 6.0.5
- SQLite
- HTML
- CSS
- WhiteNoise
- Gunicorn
- ASGI

## 📁 Project Structure

```text
SEN310_Scheduler/
│
├── booking/
│   ├── migrations/
│   ├── templates/
│   │   └── index.html
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── scheduler_project/
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── staticfiles/
│
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
