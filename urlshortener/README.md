# Django URL Shortener

A simple URL shortener web application built with Django. Accepts long URLs, generates short links, and redirects users to the original URL. Includes a web interface and Docker support for easy setup.

## Features
- Shorten long URLs to a short code (e.g., http://127.0.0.1:8000/abc123)
- Redirects short links to the original URL
- Stores mappings in a database (SQLite by default)
- Clean Bootstrap-based UI
- Docker and docker-compose support for one-command startup

## Quick Start (Local)

1. **Clone the repository:**
   ```sh
   git clone <your-repo-url>
   cd urlshortener
   ```

2. **Install dependencies:**
   ```sh
   pip install -r requirements.txt
   ```

3. **Run migrations:**
   ```sh
   python manage.py migrate
   ```

4. **Start the development server:**
   ```sh
   python manage.py runserver
   ```

5. **Open in your browser:**
   Visit [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

## Quick Start (Docker)

1. **Build and run with Docker Compose:**
   ```sh
   docker-compose up --build
   ```

2. **Open in your browser:**
   Visit [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

## Deployment Notes
- For production, use Gunicorn or uWSGI instead of Django's development server.
- Set `DEBUG = False` and configure `ALLOWED_HOSTS` in `urlshortener/settings.py`.
- Use a production database (e.g., PostgreSQL) and configure static file serving.
- Set a strong `SECRET_KEY` and review Django security settings.

## Project Structure
```
urlshortener/
├── Dockerfile
├── docker-compose.yml
├── manage.py
├── requirements.txt
├── db.sqlite3
├── shortener/
│   ├── templates/shortener/
│   │   ├── home.html
│   │   └── shortened.html
│   ├── ...
├── urlshortener/
│   ├── settings.py
│   ├── urls.py
│   └── ...
```

## License
MIT
