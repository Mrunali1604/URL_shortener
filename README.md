# URL Shortener & Analytics Platform

A Django-based URL shortening platform with authenticated URL management, Base62 short-code generation, Redis caching, and click-level analytics.

## Features

* User registration, login, and logout
* Authenticated URL creation
* Base62 short-code generation
* Redis caching for frequently accessed URLs
* Database fallback on Redis cache misses
* Automatic click tracking
* IP address, timestamp, and user-agent analytics
* Per-user URL management
* Update and delete shortened URLs
* Analytics dashboard
* Recent click history

## Tech Stack

* **Backend:** Django
* **Language:** Python
* **Database:** SQLite
* **Caching:** Redis
* **Frontend:** HTML, CSS, JavaScript, jQuery
* **Version Control:** Git & GitHub

## How It Works

When a user creates a shortened URL, the application stores the original URL in the database and generates a compact Base62 short code from the database ID.

When a short URL is accessed, the application first checks Redis for the corresponding URL.

### Cache Hit

If the short code is present in Redis:

1. The cached URL information is retrieved.
2. Click analytics are recorded.
3. The user is redirected to the original URL.

This avoids repeatedly querying the database for the URL mapping.

### Cache Miss

If the short code is not present in Redis:

1. The application retrieves the URL from the database.
2. The URL information is stored in Redis.
3. Click analytics are recorded.
4. The user is redirected to the original URL.

This allows frequently accessed links to be served through the cache while retaining the database as the persistent source of information.

## Analytics

Each successful short-URL visit records click information including:

* Timestamp
* IP address
* User-agent
* Associated shortened URL

The dashboard provides:

* Total click count
* Last-click information
* Recent click history
* Original URL information

## Authentication

Users must be logged in to create shortened URLs.

Each URL is associated with its owner, allowing users to manage their own URLs through the application.

Authenticated users can:

* View their URLs
* View analytics
* Update URLs
* Delete URLs

## Project Structure

```text
URL_shortener/
│
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── urlshortener/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── ...
│
└── urlapp/
    ├── models.py
    ├── views.py
    ├── urls.py
    ├── templates/
    └── static/
```

## Running Locally

### 1. Clone the repository

```bash
git clone https://github.com/Mrunali1604/URL_shortener.git
cd URL_shortener
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

On Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply database migrations

```bash
python manage.py migrate
```

### 5. Start Redis

The application expects Redis to be available locally at:

```text
redis://127.0.0.1:6379
```

Make sure your Redis server is running before starting the application.

### 6. Start Django

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

## Future Improvements

Possible future improvements include:

* PostgreSQL for production workloads
* URL expiration
* Custom short aliases
* Rate limiting
* Background processing for analytics
* More detailed analytics and visualizations
* Docker-based deployment
* Cloud deployment

## Author

**Mrunali Barapatre**

IIT Bombay — Electrical Engineering
