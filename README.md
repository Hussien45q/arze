# Arze

A server-rendered Flask web app for discovering places, restaurants, hotels, and
events — with user accounts, favorites, and reviews, plus an admin dashboard.

Built with Flask, Flask-Login, Flask-SQLAlchemy, and Jinja2 templates (no JSON API).

## Features

- Browse places, food, hotels, events, culture, and a map view
- User sign up / log in (Flask-Login)
- Favorite items and leave reviews
- Admin dashboard to add, edit, and delete content

## Getting started

```bash
# 1. (optional) create and activate a virtual environment
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # macOS/Linux

# 2. install dependencies
pip install -r requirements.txt

# 3. run the app
python app.py
```

Then open http://127.0.0.1:5000/

The SQLite database is created and seeded automatically on first run
(in `database/arze.db`).

### Default admin account

Created automatically by `seed.py` on first run:

- **email:** `admin@arze.example`
- **password:** `admin1234`

> Change the admin credentials and `SECRET_KEY` in `app.py` before deploying.

## Project structure

```
arze/
├── app.py            # Flask app, routes, auth, admin
├── models.py         # SQLAlchemy models
├── seed.py           # Seeds the database on first run
├── requirements.txt
├── static/           # CSS, JS, images
└── templates/        # Jinja2 templates
```
