# AI Powered Smart Factory Safety and Logistics Monitoring System

Production-ready Flask backend foundation for a smart factory safety and logistics monitoring system.

## Tech Stack

- Python 3.12
- Flask
- MySQL
- SQLAlchemy
- Bootstrap 5
- OpenCV
- YOLOv8
- Environment variables with `.env`
- Flask-Login
- Application logging

## Project Structure

```text
backend/
    app.py
    config.py
    database.py
    requirements.txt
    .env.example
models/
routes/
services/
ai/
templates/
static/
uploads/
reports/
weights/
README.md
```

## Setup

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python app.py
```

The Flask application will start at `http://127.0.0.1:5000`.
