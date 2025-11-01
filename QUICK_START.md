# Quick Start Guide - Project Gutenberg API

## Server Status
✅ **Server is running at:** http://localhost:8000

## Try These Examples Now

Open these URLs in your browser:

### Browseable API Interface
- **Main Page**: http://localhost:8000/
- **API Root**: http://localhost:8000/api/
- **Books Endpoint**: http://localhost:8000/api/book/

### Quick cURL Examples

#### 1. Get all available endpoints
```bash
curl http://localhost:8000/api/
```

#### 2. Get list of books (currently empty)
```bash
curl http://localhost:8000/api/book/
```

#### 3. Try the browseable API in your browser
Open http://localhost:8000/api/book/ to see the interactive API interface!

## Load Real Data

To get actual Project Gutenberg books:

```bash
# Download the database
wget https://github.com/GnikDroy/gutenberg_api/releases/download/1.0.1%2Bdb/books.sqlite3.xz

# Extract it
unxz books.sqlite3.xz

# Load into Django
source venv/bin/activate
python manage.py load_db --clear books.sqlite3

# Then try:
curl http://localhost:8000/api/book/
```

## Common API Queries

Once data is loaded, try these:

```bash
# Search for books
curl "http://localhost:8000/api/book/?search=Dickens"

# Most popular books
curl "http://localhost:8000/api/book/?ordering=-downloads"

# Books in English
curl "http://localhost:8000/api/book/?languages=en"

# Get a specific book
curl "http://localhost:8000/api/book/1342/"

# Combined filters
curl "http://localhost:8000/api/book/?search=Dickens&ordering=-downloads"
```

## Documentation

See `API_USAGE_EXAMPLES.md` for complete documentation with examples in:
- cURL
- Python
- JavaScript

## Server Management

**Stop the server:**
Press `Ctrl+C` in the terminal where the server is running

**Restart the server:**
```bash
source venv/bin/activate
python manage.py runserver
```
