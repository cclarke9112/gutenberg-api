# Project Gutenberg API - Usage Examples

The API is currently running at **http://localhost:8000**

## API Endpoints

The API provides the following main endpoints:

- `/api/book/` - Books
- `/api/person/` - Authors/Persons
- `/api/language/` - Languages
- `/api/subject/` - Subjects
- `/api/bookshelf/` - Bookshelves/Categories
- `/api/resource/` - Resources (ebook files)
- `/api/agent/` - Agents (authors with their roles)
- `/api/agent_type/` - Agent Types (author, illustrator, etc.)

## Basic API Calls

### 1. Get API Root
See all available endpoints:
```bash
curl http://localhost:8000/api/
```

**Response:**
```json
{
    "book": "http://localhost:8000/api/book/",
    "bookshelf": "http://localhost:8000/api/bookshelf/",
    "agent_type": "http://localhost:8000/api/agent_type/",
    "person": "http://localhost:8000/api/person/",
    "resource": "http://localhost:8000/api/resource/",
    "agent": "http://localhost:8000/api/agent/",
    "language": "http://localhost:8000/api/language/",
    "subject": "http://localhost:8000/api/subject/"
}
```

### 2. Get List of Books (Paginated)
```bash
curl http://localhost:8000/api/book/
```

**Response:**
```json
{
    "count": 0,
    "next": null,
    "previous": null,
    "results": []
}
```

### 3. Search Books
Search by title or author name:
```bash
curl "http://localhost:8000/api/book/?search=Jane"
curl "http://localhost:8000/api/book/?search=Dickens"
```

### 4. Filter Books by Language
```bash
curl "http://localhost:8000/api/book/?languages=en"
```

### 5. Order Books by Popularity
Get most downloaded books first:
```bash
curl "http://localhost:8000/api/book/?ordering=-downloads"
```

Get least downloaded books:
```bash
curl "http://localhost:8000/api/book/?ordering=downloads"
```

### 6. Filter by Author Name
```bash
curl "http://localhost:8000/api/book/?agent_name_contains=Dickens"
```

### 7. Filter by Downloads Range
```bash
curl "http://localhost:8000/api/book/?downloads_range_min=10000&downloads_range_max=50000"
```

### 8. Pagination
Get specific pages:
```bash
curl "http://localhost:8000/api/book/?page=2"
curl "http://localhost:8000/api/book/?page=3"
```

### 9. Get Single Book Details
```bash
curl "http://localhost:8000/api/book/1342/"
```

### 10. Filter by Title Contains
```bash
curl "http://localhost:8000/api/book/?title_contains=Adventures"
```

### 11. Filter by Bookshelf Category
```bash
curl "http://localhost:8000/api/book/?has_bookshelf=Science%20Fiction"
```

### 12. Combined Filters
You can combine multiple filters:
```bash
curl "http://localhost:8000/api/book/?search=Dickens&ordering=-downloads&languages=en"
```

### 13. Get All Languages
```bash
curl http://localhost:8000/api/language/
```

### 14. Get All Subjects
```bash
curl http://localhost:8000/api/subject/
```

### 15. Get All Authors
```bash
curl http://localhost:8000/api/person/
```

## Python Example

Here's how to use the API with Python and the `requests` library:

```python
import requests
import json

BASE_URL = "http://localhost:8000/api"

# Get list of books
response = requests.get(f"{BASE_URL}/book/")
books = response.json()
print(f"Total books: {books['count']}")
print(json.dumps(books['results'][:3], indent=2))

# Search for books
response = requests.get(f"{BASE_URL}/book/", params={"search": "Dickens"})
results = response.json()
print(f"Found {results['count']} books")

# Get most popular books
response = requests.get(f"{BASE_URL}/book/", params={"ordering": "-downloads"})
popular = response.json()
print(f"Most popular book: {popular['results'][0] if popular['results'] else 'None'}")

# Get single book details
response = requests.get(f"{BASE_URL}/book/1342/")
book = response.json()
print(json.dumps(book, indent=2))
```

## JavaScript/Fetch Example

```javascript
// Get list of books
fetch('http://localhost:8000/api/book/')
  .then(response => response.json())
  .then(data => {
    console.log(`Total books: ${data.count}`);
    console.log(data.results);
  });

// Search books
fetch('http://localhost:8000/api/book/?search=Dickens')
  .then(response => response.json())
  .then(data => console.log(data));

// Get single book
fetch('http://localhost:8000/api/book/1342/')
  .then(response => response.json())
  .then(data => console.log(data));
```

## Book Response Format

When you get a book, here's the structure:

```json
{
    "id": 1342,
    "type": "Text",
    "title": "Pride and Prejudice",
    "description": "https://en.wikipedia.org/wiki/Pride_and_Prejudice",
    "downloads": 43379,
    "license": "http://www.gutenberg.org/license",
    "subjects": [
        "Man-woman relationships -- Fiction",
        "Courtship -- Fiction",
        "Social classes -- Fiction"
    ],
    "bookshelves": [
        "Best Books Ever Listings",
        "Harvard Classics"
    ],
    "languages": [
        "en"
    ],
    "agents": [
        {
            "id": 1,
            "person": "Jane Austen",
            "type": "aut"
        }
    ],
    "resources": [
        {
            "id": 1,
            "uri": "https://www.gutenberg.org/files/1342/1342-0.txt",
            "type": "text/plain"
        }
    ]
}
```

## Available Filters for Books

| Filter | Description | Example |
|--------|-------------|---------|
| `search` | Search in title and author names | `?search=Jane` |
| `languages` | Filter by language | `?languages=en` |
| `type` | Filter by book type | `?type=Text` |
| `title_contains` | Title contains text | `?title_contains=Adventure` |
| `description_contains` | Description contains text | `?description_contains=love` |
| `downloads_range_min` | Minimum downloads | `?downloads_range_min=10000` |
| `downloads_range_max` | Maximum downloads | `?downloads_range_max=50000` |
| `has_bookshelf` | Filter by bookshelf | `?has_bookshelf=Science Fiction` |
| `has_resource_type` | Filter by resource type | `?has_resource_type=text/plain` |
| `has_agent_type` | Filter by agent type | `?has_agent_type=aut` |
| `agent_name_contains` | Author name contains | `?agent_name_contains=Dickens` |
| `agent_alias_contains` | Author alias contains | `?agent_alias_contains=Mark Twain` |
| `ordering` | Sort by field | `?ordering=-downloads` (desc) or `?ordering=title` (asc) |

## Note: Database Status

⚠️ **The current instance has an empty database.** To populate it with Project Gutenberg data:

1. Download the SQLite database from the GitHub releases:
   ```bash
   wget https://github.com/GnikDroy/gutenberg_api/releases/download/1.0.1%2Bdb/books.sqlite3.xz
   unxz books.sqlite3.xz
   ```

2. Load the database:
   ```bash
   source venv/bin/activate
   python manage.py load_db --clear books.sqlite3
   ```

3. Then all the API calls above will return actual book data!

## Browseable API

You can also visit the API in your browser for a nice interactive interface:
- **Main page**: http://localhost:8000/
- **API root**: http://localhost:8000/api/
- **Books**: http://localhost:8000/api/book/

The browseable API provides a user-friendly interface to explore all endpoints, filters, and test queries directly in your browser.

