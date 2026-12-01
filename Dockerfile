FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    TZ=Europe/Paris

RUN apt-get update && apt-get install -y --no-install-recommends tzdata \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY scan_checker_discord.py scheduler.py ./
COPY src/*.py src/

# data/ (liste + suivi) et logs/ sont montés en volume par docker-compose
CMD ["python", "scheduler.py"]
