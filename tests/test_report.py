"""Automated pytest tests for report.py using small made-up datasets."""

import pytest

from report import (
    calculate_average_price,
    count_books,
    count_five_star_books,
    find_cheapest_book,
    main,
    summarize_by_category,
)

SAMPLE_BOOKS = [
    {
        "title": "Wandering the Alps",
        "category": "Travel",
        "price": 20.00,
        "rating": 5,
        "in_stock": True,
    },
    {
        "title": "The Locked Study",
        "category": "Mystery",
        "price": 12.50,
        "rating": 3,
        "in_stock": True,
    },
    {
        "title": "Midnight Clues",
        "category": "Mystery",
        "price": 17.50,
        "rating": 5,
        "in_stock": False,
    },
    {
        "title": "Quantum Basics",
        "category": "Science",
        "price": 30.00,
        "rating": 4,
        "in_stock": True,
    },
]


def test_total_book_count():
    """Verify count_books returns the exact number of books in the list."""
    assert count_books(SAMPLE_BOOKS) == 4


def test_average_price():
    """Verify calculate_average_price computes the arithmetic mean correctly."""
    # (20.00 + 12.50 + 17.50 + 30.00) / 4 = 80.00 / 4 = 20.00
    assert calculate_average_price(SAMPLE_BOOKS) == pytest.approx(20.00)


def test_cheapest_book():
    """Verify find_cheapest_book returns the book with the lowest price."""
    cheapest = find_cheapest_book(SAMPLE_BOOKS)
    assert cheapest is not None
    assert cheapest["title"] == "The Locked Study"
    assert cheapest["price"] == 12.50


def test_five_star_book_count():
    """Verify count_five_star_books counts only books with rating == 5."""
    assert count_five_star_books(SAMPLE_BOOKS) == 2


def test_zero_five_star_books():
    """Verify count_five_star_books returns 0 when no book has a 5-star rating."""
    no_five_star_books = [
        {
            "title": "Budget Travel Guide",
            "category": "Travel",
            "price": 15.00,
            "rating": 2,
            "in_stock": True,
        },
        {
            "title": "Everyday Chemistry",
            "category": "Science",
            "price": 25.00,
            "rating": 4,
            "in_stock": True,
        },
    ]
    assert count_five_star_books(no_five_star_books) == 0


def test_summarize_by_category():
    """Verify summarize_by_category computes counts and average prices per category."""
    summary = summarize_by_category(SAMPLE_BOOKS)
    assert summary["Travel"]["count"] == 1
    assert summary["Travel"]["average_price"] == pytest.approx(20.00)
    assert summary["Mystery"]["count"] == 2
    assert summary["Mystery"]["average_price"] == pytest.approx(15.00)
    assert summary["Science"]["count"] == 1
    assert summary["Science"]["average_price"] == pytest.approx(30.00)


def test_missing_file_handled_gracefully(tmp_path, capsys):
    """Verify main() prints a helpful message and returns 1 when books.json is missing."""
    missing_path = tmp_path / "books.json"
    exit_code = main(missing_path)
    captured = capsys.readouterr()
    assert exit_code == 1
    assert "Could not find 'books.json'" in captured.out
    assert "Traceback" not in captured.out
