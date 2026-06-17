# Emotion Sense AI

AI-powered Human Emotion Analysis Backend using:

- FastAPI
- PostgreSQL
- Groq
- Docker
- AWS EC2

## Features

- User Management
- Emotion Detection
- Sentiment Analysis
- Emotion History Tracking
- AI Generated Insights
- REST APIs
- Docker Support
- Cloud Deployment

## Run Locally

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate

Windows

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run FastAPI

```bash
uvicorn app.main:app --reload
```

Open:

```text
http://localhost:8000/docs
```

## Docker

Build

```bash
docker build -t emotion-sense .
```

Run

```bash
docker run -p 8000:8000 emotion-sense
```

## Docker Compose

```bash
docker compose up
```