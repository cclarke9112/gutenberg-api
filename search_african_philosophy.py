#!/usr/bin/env python3
"""
Example: Search for African philosophy books with text/plain; charset=utf-8 resource type

This script demonstrates how to find books matching specific criteria using the API.
"""

import requests
import json


BASE_URL = "http://localhost:8000/api"


def search_african_philosophy_books(limit=10):
    """
    Search for African philosophy books with text/plain; charset=utf-8 resource type
    
    Args:
        limit: Maximum number of books to return (default: 10)
    """
    # First, let's search for books with "African" in the subject
    # and text/plain; charset=utf-8 as the resource type
    params = {
        "has_subject": "African philosophy",
        "has_resource_type": "text/plain; charset=utf-8",
        "page_size": limit  # Request specific number per page
    }
    
    print(f"Searching for African philosophy books with text/plain; charset=utf-8 resource type...")
    print(f"API URL: {BASE_URL}/book/")
    print(f"Parameters: {params}\n")
    
    response = requests.get(f"{BASE_URL}/book/", params=params)
    
    if response.status_code != 200:
        print(f"Error: {response.status_code}")
        print(response.text)
        return []
    
    data = response.json()
    books = data.get('results', [])
    
    print(f"Found {data.get('count', 0)} total books")
    print(f"Returned {len(books)} books in this page\n")
    print("="*80)
    
    for i, book in enumerate(books[:limit], 1):
        print(f"\n{i}. {book.get('title', 'Unknown Title')}")
        print(f"   ID: {book.get('id')}")
        print(f"   Downloads: {book.get('downloads', 0):,}")
        
        # Show subjects
        subjects = book.get('subjects', [])
        if subjects:
            print(f"   Subjects: {', '.join(subjects[:3])}{'...' if len(subjects) > 3 else ''}")
        
        # Show resource types
        resources = book.get('resources', [])
        resource_types = [r.get('type') for r in resources]
        print(f"   Resource types: {', '.join(set(resource_types))}")
        
        # Show authors
        agents = book.get('agents', [])
        if agents:
            authors = [a.get('person') for a in agents if a.get('person')]
            if authors:
                print(f"   Authors: {', '.join(authors[:2])}{'...' if len(authors) > 2 else ''}")
    
    return books[:limit]


if __name__ == '__main__':
    print("="*80)
    print("African Philosophy Books Search")
    print("="*80)
    print()
    
    books = search_african_philosophy_books(limit=10)
    
    if not books:
        print("\nNo books found. Possible reasons:")
        print("1. The database might not be loaded")
        print("2. There might not be books with this exact subject and resource type")
        print("3. Try different search terms (e.g., 'African' alone, or 'philosophy')")
        
        print("\nTrying alternative search with just 'African' in subject...")
        params = {
            "has_subject": "African",
            "has_resource_type": "text/plain; charset=utf-8",
            "page_size": 10
        }
        response = requests.get(f"{BASE_URL}/book/", params=params)
        if response.status_code == 200:
            data = response.json()
            print(f"Found {data.get('count', 0)} books with 'African' in subject")
            if data.get('count', 0) > 0:
                print("\nSample subjects found:")
                for book in data.get('results', [])[:5]:
                    subjects = book.get('subjects', [])
                    african_subjects = [s for s in subjects if 'african' in s.lower()]
                    if african_subjects:
                        print(f"  - {', '.join(african_subjects[:2])}")

