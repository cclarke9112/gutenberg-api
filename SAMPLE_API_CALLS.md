# Sample API Calls - Project Gutenberg API

✅ **Database Successfully Loaded!** You now have access to **68,467 books**.

## Try These API Calls Now

### 1. Get All Books (First Page)
```bash
curl http://localhost:8000/api/book/
```

**Response:** 68,467 books with first 10 shown

### 2. Search for Books by Title or Author
```bash
# Search for "Dickens"
curl "http://localhost:8000/api/book/?search=Dickens"

# Search for "Jane Austen"
curl "http://localhost:8000/api/book/?search=Jane"

# Search for "Sherlock"
curl "http://localhost:8000/api/book/?search=Sherlock"
```

### 3. Most Popular Books (Sorted by Downloads)
```bash
curl "http://localhost:8000/api/book/?ordering=-downloads"
```

Top result: **Pride and Prejudice** with 34,176 downloads!

### 4. Get Books by Author Name
```bash
curl "http://localhost:8000/api/book/?agent_name_contains=Dickens"
```

Returns **228 books by Charles Dickens**

### 5. Filter by Language
```bash
# English books
curl "http://localhost:8000/api/book/?languages=en"

# French books
curl "http://localhost:8000/api/book/?languages=fr"
```

### 6. Get Single Book Details
```bash
# Pride and Prejudice (ID: 1342)
curl "http://localhost:8000/api/book/1342/"

# A Tale of Two Cities (ID: 98)
curl "http://localhost:8000/api/book/98/"
```

### 7. Filter by Bookshelf Category
```bash
curl "http://localhost:8000/api/book/?has_bookshelf=Science%20Fiction"
```

### 8. Get All Authors
```bash
curl http://localhost:8000/api/person/
```

### 9. Get All Languages
```bash
curl http://localhost:8000/api/language/
```

### 10. Get All Subjects/Topics
```bash
curl http://localhost:8000/api/subject/
```

### 11. Combined Filters
```bash
# Search Dickens, sort by popularity
curl "http://localhost:8000/api/book/?search=Dickens&ordering=-downloads"

# English books sorted by downloads
curl "http://localhost:8000/api/book/?languages=en&ordering=-downloads"
```

### 12. Pagination
```bash
# Get page 2
curl "http://localhost:8000/api/book/?page=2"

# Get page 10
curl "http://localhost:8000/api/book/?page=10"
```

## Browse in Your Browser

**Open these URLs in your browser for the interactive API interface:**

1. **Main Page:** http://localhost:8000/
2. **API Root:** http://localhost:8000/api/
3. **Books:** http://localhost:8000/api/book/
4. **Search Page:** http://localhost:8000/api/book/?search=Dickens
5. **Most Popular:** http://localhost:8000/api/book/?ordering=-downloads

## Quick Stats

- **Total Books:** 68,467
- **Total Authors (Persons):** Check with `curl http://localhost:8000/api/person/`
- **Total Languages:** Check with `curl http://localhost:8000/api/language/`
- **Total Subjects:** Check with `curl http://localhost:8000/api/subject/`

## Example Full Book Response

```json
{
    "id": 1342,
    "type": null,
    "title": "Pride and Prejudice",
    "description": "This title is also available as https://www.gutenberg.org/ebooks/42671",
    "downloads": 34176,
    "license": "http://www.gutenberg.org/license",
    "subjects": [
        "Sisters -- Fiction",
        "Courtship -- Fiction",
        "England -- Fiction",
        "Love stories",
        "Domestic fiction",
        "Social classes -- Fiction",
        "Young women -- Fiction",
        "PR"
    ],
    "bookshelves": [
        "Harvard Classics",
        "Best Books Ever Listings"
    ],
    "languages": [
        "en"
    ],
    "agents": [
        {
            "id": 735,
            "person": "Austen, Jane",
            "type": "Author"
        }
    ],
    "resources": [
        {
            "id": 50933,
            "uri": "https://www.gutenberg.org/ebooks/1342.html.images",
            "type": "text/html"
        },
        {
            "id": 50931,
            "uri": "https://www.gutenberg.org/files/1342/1342-0.txt",
            "type": "text/plain; charset=utf-8"
        },
        {
            "id": 50926,
            "uri": "https://www.gutenberg.org/ebooks/1342.epub.images",
            "type": "application/epub+zip"
        }
        // ... more resource formats
    ]
}
```

## Need More Examples?

See `API_USAGE_EXAMPLES.md` for complete documentation.
