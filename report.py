"""Offline book price comparison report for Book Tracker.

Reads local book records from books.json and prints summary statistics
without making any network or API calls.
"""

import json
from pathlib import Path
from typing import Any

DEFAULT_DATA_FILE = Path(__file__).parent / "books.json"


def load_books(filepath: str | Path = DEFAULT_DATA_FILE) -> list[dict[str, Any]]:
    """Load book records from a JSON file."""
    path = Path(filepath)
    with path.open("r", encoding="utf-8") as file:
        data = json.load(file)
    if not isinstance(data, list):
        raise ValueError("Expected books.json to contain a JSON list of book records.")
    return data


def count_books(books: list[dict[str, Any]]) -> int:
    """Return the total number of books."""
    return len(books)


def calculate_average_price(books: list[dict[str, Any]]) -> float:
    """Return the average price across a list of books (0.0 if empty)."""
    if not books:
        return 0.0
    total_price = sum(book["price"] for book in books)
    return total_price / len(books)


def find_cheapest_book(books: list[dict[str, Any]]) -> dict[str, Any] | None:
    """Return the book dictionary with the lowest price, or None if empty."""
    if not books:
        return None
    return min(books, key=lambda book: book["price"])


def count_five_star_books(books: list[dict[str, Any]]) -> int:
    """Return the number of books with a 5-star rating."""
    return sum(1 for book in books if book["rating"] == 5)


def summarize_by_category(books: list[dict[str, Any]]) -> dict[str, dict[str, float | int]]:
    """Calculate book count and average price for each category."""
    grouped: dict[str, list[dict[str, Any]]] = {}
    for book in books:
        category = book["category"]
        grouped.setdefault(category, []).append(book)

    summary: dict[str, dict[str, float | int]] = {}
    for category, category_books in grouped.items():
        summary[category] = {
            "count": count_books(category_books),
            "average_price": calculate_average_price(category_books),
        }
    return summary


def format_report(books: list[dict[str, Any]]) -> str:
    """Build a formatted text report from a list of book dictionaries."""
    total_books = count_books(books)
    overall_avg = calculate_average_price(books)
    cheapest = find_cheapest_book(books)
    five_star_count = count_five_star_books(books)
    category_summary = summarize_by_category(books)

    lines = [
        "=== Book Tracker Price Report ===",
        "",
        f"Total books:      {total_books}",
        f"Average price:    £{overall_avg:.2f}",
    ]

    if cheapest is not None:
        lines.append(f"Cheapest book:    {cheapest['title']} (£{cheapest['price']:.2f})")
    else:
        lines.append("Cheapest book:    N/A")

    lines.extend([
        f"Five-star books:  {five_star_count}",
        "",
        "Category Summary:",
        f"{'Category':<15} {'Books':>7} {'Average Price':>15}",
        "-" * 39,
    ])

    for category, stats in category_summary.items():
        avg_price_str = f"£{stats['average_price']:.2f}"
        lines.append(f"{category:<15} {stats['count']:>7} {avg_price_str:>15}")

    overall_avg_str = f"£{overall_avg:.2f}"
    lines.append("-" * 39)
    lines.append(f"{'All':<15} {total_books:>7} {overall_avg_str:>15}")

    return "\n".join(lines)


def print_report(books: list[dict[str, Any]]) -> None:
    """Print the formatted book price report to standard output."""
    print(format_report(books))


def main(filepath: str | Path = DEFAULT_DATA_FILE) -> int:
    """Load books.json and print the report, handling missing files gracefully."""
    path = Path(filepath)
    try:
        books = load_books(path)
    except FileNotFoundError:
        print(f"Error: Could not find '{path.name}' at '{path}'.")
        print("How to fix this:")
        print("  1. Restore books.json from Git: git checkout -- books.json")
        print("  2. Or regenerate it by mapping and scraping Travel, Mystery, and Science")
        print("     on https://books.toscrape.com using the Firecrawl MCP server (see README.md).")
        return 1
    except json.JSONDecodeError as exc:
        print(f"Error: '{path.name}' contains invalid JSON ({exc}).")
        print("Restore a valid books.json file or regenerate it from the source catalogue.")
        return 1

    print_report(books)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
