FROM python:3.11-slim

# Prevent Python from writing .pyc files & buffering stdout
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

WORKDIR /app

# Install system dependencies (if needed for Pillow/QR code later)
RUN apt-get update && apt-get install -y build-essential libpq-dev && rm -rf /var/lib/apt/lists/*

# Install python dependencies
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# Copy the project code
COPY . /app/

# WhiteNoise static file handling
RUN python manage.py collectstatic --noinput

# Run migrations automatically
RUN python manage.py migrate

EXPOSE 8000

# Run with gunicorn
CMD ["gunicorn", "urlshortener.wsgi:application", "--bind", "0.0.0.0:8000"]