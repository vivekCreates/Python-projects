# Python-projects

## 1. Fake News Generator

A simple Python project that generates random fake news headlines by combining subjects, actions, and objects.

**Features:**
- FastAPI backend with REST API
- Interactive web frontend
- Random headline generation

**Tech Stack:** Python, FastAPI, HTML/CSS/JavaScript

**How to Run:**
1. Install dependencies: `pip install fastapi uvicorn`
2. Run backend: `uvicorn backend/main:app --reload`
3. Open `frontend/index.html` in browser
4. Click "More News" to generate headlines

**API:** `GET /news` returns a random fake news headline

