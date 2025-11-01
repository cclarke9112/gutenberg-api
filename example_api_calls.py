#!/usr/bin/env python3
"""
Example API calls for the Project Gutenberg API

This script demonstrates how to interact with the Gutenberg API.
Make sure the server is running at http://localhost:8000
"""

import requests
import json


BASE_URL = "http://localhost:8000/api"


def print_response(title, response):
    """Helper function to print formatted responses"""
    print(f"\n{'='*60}")
    print(f"=== {title} ===")
    print('='*60)
    try:
        data = response.json()
        print(json.dumps(data, indent=2))
    except json.JSONDecodeError:
        print(response.text)


# 1. Get API Root (all available endpoints)
print("\n1. API Root - All available endpoints")
response = requests.get(BASE_URL)
print_response("API Root", response)

# 2. Get List of Books (paginated, first 10)
print("\n2. List of Books (first page)")
response = requests.get(f"{BASE_URL}/book/")
print_response("Books List", response)

# 3. Search Books by Title
print("\n3. Search Books by Title")
response = requests.get(f"{BASE_URL}/book/", params={"search": "Jane"})
print_response("Search: 'Jane'", response)

# 4. Filter Books by Language
print("\n4. Filter Books by Language")
response = requests.get(f"{BASE_URL}/book/", params={"languages": "en"})
print_response("Books in English", response)

# 5. Order Books by Downloads (most popular first)
print("\n5. Order Books by Downloads (descending)")
response = requests.get(f"{BASE_URL}/book/", params={"ordering": "-downloads"})
print_response("Most Popular Books", response)

# 6. Get Books with Specific Author
print("\n6. Filter Books by Author")
response = requests.get(f"{BASE_URL}/book/", params={"agent_name_contains": "Dickens"})
print_response("Books by Charles Dickens", response)

# 7. Get Books by Downloads Range
print("\n7. Filter by Downloads Range")
response = requests.get(f"{BASE_URL}/book/", params={
    "downloads_range_min": 10000,
    "downloads_range_max": 50000
})
print_response("Books with 10k-50k downloads", response)

# 8. Get Next Page of Results
print("\n8. Get Next Page")
response = requests.get(f"{BASE_URL}/book/", params={"page": 2})
print_response("Page 2 of Books", response)

# 9. Get Single Book Details (by ID)
print("\n9. Get Single Book by ID")
response = requests.get(f"{BASE_URL}/book/1342/")  # Pride and Prejudice
print_response("Book #1342 Details", response)

# 10. Get List of Languages
print("\n10. List of Available Languages")
response = requests.get(f"{BASE_URL}/language/")
print_response("Languages", response)

# 11. Get List of Subjects
print("\n11. List of Available Subjects")
response = requests.get(f"{BASE_URL}/subject/")
print_response("Subjects", response)

# 12. Get List of Authors (Persons)
print("\n12. List of Authors")
response = requests.get(f"{BASE_URL}/person/")
print_response("Authors", response)

# Example: Combined Search and Ordering
print("\n13. Combined: Search + Ordering")
response = requests.get(f"{BASE_URL}/book/", params={
    "search": "Dickens",
    "ordering": "-downloads"
})
print_response("Dickens Books by Popularity", response)

# 14. Get Books with Specific Bookshelf
print("\n14. Filter by Bookshelf")
response = requests.get(f"{BASE_URL}/book/", params={"has_bookshelf": "Science Fiction"})
print_response("Science Fiction Books", response)

# 15. Get Books with Title Contains
print("\n15. Filter by Title Contains")
response = requests.get(f"{BASE_URL}/book/", params={"title_contains": "Adventures"})
print_response("Books with 'Adventures' in Title", response)


print("\n" + "="*60)
print("Examples complete!")
print("="*60)

