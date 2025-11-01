#!/bin/bash

# Project Gutenberg API - Sample API Calls
# The API is running at http://localhost:8000

echo "=== 1. Get API Root (all available endpoints) ==="
curl -s http://localhost:8000/api/ | python3 -m json.tool
echo -e "\n"

echo "=== 2. Get List of Books (paginated, first 10) ==="
curl -s http://localhost:8000/api/book/ | python3 -m json.tool
echo -e "\n"

echo "=== 3. Search Books by Title ==="
curl -s "http://localhost:8000/api/book/?search=Jane" | python3 -m json.tool
echo -e "\n"

echo "=== 4. Filter Books by Language ==="
curl -s "http://localhost:8000/api/book/?languages=en" | python3 -m json.tool
echo -e "\n"

echo "=== 5. Order Books by Downloads (most popular first) ==="
curl -s "http://localhost:8000/api/book/?ordering=-downloads" | python3 -m json.tool
echo -e "\n"

echo "=== 6. Get Books with Specific Author ==="
curl -s "http://localhost:8000/api/book/?agent_name_contains=Dickens" | python3 -m json.tool
echo -e "\n"

echo "=== 7. Get Books by Downloads Range ==="
curl -s "http://localhost:8000/api/book/?downloads_range_min=10000&downloads_range_max=50000" | python3 -m json.tool
echo -e "\n"

echo "=== 8. Get Next Page ==="
curl -s "http://localhost:8000/api/book/?page=2" | python3 -m json.tool
echo -e "\n"

echo "=== 9. Get Single Book Details (by ID) ==="
curl -s "http://localhost:8000/api/book/1342/" | python3 -m json.tool
echo -e "\n"

echo "=== 10. Get List of Languages ==="
curl -s "http://localhost:8000/api/language/" | python3 -m json.tool
echo -e "\n"

echo "=== 11. Get List of Subjects ==="
curl -s "http://localhost:8000/api/subject/" | python3 -m json.tool
echo -e "\n"

echo "=== 12. Get List of Authors (Persons) ==="
curl -s "http://localhost:8000/api/person/" | python3 -m json.tool
echo -e "\n"

echo "=== Example: Search and Order Combined ==="
curl -s "http://localhost:8000/api/book/?search=Dickens&ordering=-downloads" | python3 -m json.tool

