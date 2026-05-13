<div align="center">

# 📢 E'lonlar Sayti

**A full-featured announcements platform built with Django**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-07405E?style=for-the-badge&logo=sqlite&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap_5-563D7C?style=for-the-badge&logo=bootstrap&logoColor=white)

</div>

---

## 📌 About

A full-stack web application where users can post, browse, and interact with announcements. Built with Django and Bootstrap 5, featuring role-based access control, media uploads, ratings, and a comment system.

---

## ✨ Features

- 📋 **Announcements** — Create, view, edit, and delete posts with images & videos
- 🗂️ **Categories** — Filter announcements by category
- 💬 **Comments** — Authenticated users can comment; owners can edit/delete their own
- ⭐ **Rating System** — Rate announcements from 1 to 10
- 👁️ **View Counter** — Tracks how many times an announcement is viewed
- 🔐 **Authentication** — Django built-in auth with login_required protection
- 🛡️ **Role-based Access** — Admin vs regular user permissions
- ✅ **Form Validation** — Title length, date, video format, rating range checks

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, Django |
| Frontend | Bootstrap 5, Font Awesome |
| Database | SQLite |
| Media | Images (jpg/png), Videos (mp4/avi/mov) |

---

## 📁 Project Structure

    project/
    ├── project/          # Django settings & URLs
    ├── main/             # Core app (models, views, forms)
    │   ├── models.py     # Category, New, Comment
    │   ├── views.py      # CRUD views with permissions
    │   └── forms.py      # Validated forms
    ├── templates/        # HTML templates
    ├── staticfiles/      # CSS & JS
    └── media/            # Uploaded images & videos

---

## 🗄️ Models

**Category** — Announcement category (name)

**New (Announcement)** — Title, body text, date, image, video, view count, rating (1–10), category

**Comment** — Text, created time, linked announcement & user

---

## 🔐 Permissions

| Action | Who can do it |
|---|---|
| View announcements | Everyone |
| Add announcement | Logged-in users |
| Edit / Delete announcement | Admin only |
| Add comment | Logged-in users |
| Edit comment | Comment owner |
| Delete comment | Comment owner or Admin |
| Manage categories | Admin only |

---

## 🚀 Getting Started

    git clone https://github.com/infinity-full-stack/mywebsite.git
    cd mywebsite
    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py createsuperuser
    python manage.py runserver

Then open: **http://127.0.0.1:8000**

---

## 👨‍💻 Developer

**Muhammadqodir** — Fullstack & Flutter Developer

[![Telegram](https://img.shields.io/badge/Telegram-2CA5E0?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/infinity_x7)
[![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/infinity-full-stack)
