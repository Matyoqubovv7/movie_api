# Movie API

A simple Flask REST API serving movies data with various endpoints.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python app.py
```

## Endpoints

- `GET /api/categories` - Get all categories
- `GET /api/films` - Get all films
- `GET /api/films/<id>` - Get a single film by ID
- `GET /api/category/<slug>` - Get films by category slug
- `GET /api/search?q=<query>` - Search films by title
- `GET /api/random` - Get a random film
- `GET /api/top-rated` - Get top rated films (top 10)
