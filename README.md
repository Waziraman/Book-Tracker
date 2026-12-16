# Book Tracker

A lightweight competitor price-tracking project that extracts book catalogue data from [`https://books.toscrape.com`](https://books.toscrape.com) using the Firecrawl MCP server in Google Antigravity, stores it locally in `books.json`, and generates an offline Python pricing report with automated `pytest` tests.

## Project Purpose

A bookshop owner wants to compare their book prices against a competitor across three specific categories—**Travel**, **Mystery**, and **Science**—without repeatedly scraping the website or depending on external APIs every time they run a price summary.

## Technologies Used

- **Python 3.14+** (standard library: `json`, `pathlib`, `typing`)
- **uv** for Python environment and dependency management
- **pytest** for automated unit testing
- **Firecrawl MCP server** (via Google Antigravity) for URL discovery (`firecrawl_map`) and targeted page extraction (`firecrawl_scrape`)

## Installation

1. Ensure [uv](https://docs.astral.sh/uv/) is installed.
2. Clone or open the repository in `E:\Project\book-tracker`.
3. Sync the virtual environment and dev dependencies:

```bash
uv sync
```

*(If initializing from scratch: `uv init --no-package --python ">=3.14"` followed by `uv add --dev pytest`.)*

## Project Structure

```text
book-tracker/
├── books.json            # Scraped catalogue data (57 books across 3 categories)
├── main.py               # Default uv starter script
├── pyproject.toml        # Project configuration and dev dependencies
├── README.md             # Project documentation
├── report.py             # Offline Python price comparison report
├── tests/
│   └── test_report.py    # Automated pytest unit tests (synthetic test data)
├── uv.lock               # Locked dependency tree
└── verification.md       # Manual data verification checklist
```

## Collected Categories

Data was collected from `https://books.toscrape.com` across three categories (4 total pages, including pagination):

| Category | Pages Scraped | Books Collected |
|---|---|---:|
| **Travel** | `travel_2/index.html` | 11 |
| **Mystery** | `mystery_3/index.html`, `mystery_3/page-2.html` | 32 |
| **Science** | `science_22/index.html` | 14 |
| **Total** | **4 pages** | **57** |

Each record in `books.json` contains exactly five keys: `title` (full untruncated title), `category`, `price` (numeric GBP without `£`), `rating` (integer `1`–`5`), and `in_stock` (boolean).

## How to Run the Report (Completely Offline)

Run the report from the project root:

```bash
uv run python report.py
```

**Offline Guarantee:** `report.py` reads only the local `books.json` file using Python's built-in `json` module. It does **not** call Firecrawl, any external API, any LLM, or any network service, and it requires **no API key** to run.

If `books.json` is missing, `report.py` prints a clear message explaining how to restore it from Git or regenerate it—without showing a Python traceback.

## How to Run Automated Tests

Run the `pytest` test suite from the project root:

```bash
uv run pytest
```

*(Alternatively: `uv run python -m pytest -v`.)*

The tests in `tests/test_report.py` use a small list of synthetic (made-up) books rather than `books.json` to independently verify `count_books`, `calculate_average_price`, `find_cheapest_book`, `count_five_star_books` (including a zero five-star case), `summarize_by_category`, and missing-file handling.

## How to Recollect Data Using Firecrawl MCP

1. **Map first (`firecrawl_map`):**
   - Call `firecrawl_map` on `https://books.toscrape.com` (for example with `search: "category"`).
   - Locate the exact URLs for **Travel**, **Mystery** (including `page-2.html`), and **Science**, excluding unrelated categories such as `science-fiction_16`.
2. **Scrape only the target pages (`firecrawl_scrape`):**
   - Never use `firecrawl_crawl` or crawl the entire website.
   - Call `firecrawl_scrape` (with `formats: ["rawHtml"]` so full `<a title="...">` attributes and `star-rating` CSS classes are preserved) on each of the 4 discovered category/pagination URLs.
3. **Validate and save `books.json`:**
   - Parse each book card into `{title, category, price, rating, in_stock}`, verify types, check for duplicates/truncations, and write `books.json`.
   - Never log, print, save, or commit your Firecrawl API key.

### Why Map Must Be Used Before Scrape

Using `firecrawl_map` before `firecrawl_scrape` discovers the exact URL structure (such as category slugs like `travel_2`, `mystery_3`, `science_22` and pagination pages like `mystery_3/page-2.html`) cheaply without downloading page bodies. This prevents guessing URLs, avoids accidentally scraping unrelated categories (like Science Fiction), eliminates unnecessary credit usage, and ensures we never crawl the entire site.

## Manual Verification Process & Status

Because automated extraction can still miss subtle formatting differences, `books.json` should be manually spot-checked against the live website using [verification.md](verification.md):

1. Open the Travel, Mystery (pages 1–2), and Science pages on `https://books.toscrape.com`.
2. Verify the total book counts for each category.
3. Spot-check at least **3 books per category** across all five fields (`title`, `category`, `price`, `rating`, `in_stock`).
4. Record any corrections and update the status in `verification.md`.

- **Current Manual Verification Status:** **Pending manual verification** (automated schema and count checks passed; manual spot-checking against the live site has not yet been confirmed by the project owner).
