# Manual Data Verification — Book Tracker

This checklist is for **manual verification** of `books.json` against the live competitor website (`https://books.toscrape.com`).

> **Note:** Automated schema and count checks have been run, but **manual verification against the website has NOT been completed yet**. Please open the category pages below in your browser, compare at least 3 books per category against `books.json`, record your findings, and update the Final Verification Status once done.

---

## 1. Category Record Counts

| Category | Source Page(s) | Expected Count | Actual Count (`books.json`) | Count Matches? |
|---|---|---:|---:|---|
| Travel | `https://books.toscrape.com/catalogue/category/books/travel_2/index.html` | 11 | 11 | [ ] Yes / [ ] No |
| Mystery | `https://books.toscrape.com/catalogue/category/books/mystery_3/index.html`<br>`https://books.toscrape.com/catalogue/category/books/mystery_3/page-2.html` | 32 | 32 | [ ] Yes / [ ] No |
| Science | `https://books.toscrape.com/catalogue/category/books/science_22/index.html` | 14 | 14 | [ ] Yes / [ ] No |
| **Total** | **4 scraped pages** | **57** | **57** | [ ] Yes / [ ] No |

---

## 2. Spot-Check: 3 Books Per Category

Compare each of the five fields (`title`, `category`, `price`, `rating`, `in_stock`) in `books.json` against the live website. You may check the suggested books below or replace them with any 3 books from each category.

### Travel (3 Books)

#### Travel Book 1
- **From `books.json`:** `title`: `"It's Only the Himalayas"` | `category`: `"Travel"` | `price`: `45.17` | `rating`: `2` | `in_stock`: `true`
- **Website `title`:** ________________________
- **Website `category`:** ________________________
- **Website `price`:** ________________________
- **Website `rating`:** ________________________
- **Website `in_stock`:** ________________________
- **All 5 fields match?** [ ] Yes / [ ] No

#### Travel Book 2
- **From `books.json`:** `title`: `"Full Moon over Noah’s Ark: An Odyssey to Mount Ararat and Beyond"` | `category`: `"Travel"` | `price`: `49.43` | `rating`: `4` | `in_stock`: `true`
- **Website `title`:** ________________________
- **Website `category`:** ________________________
- **Website `price`:** ________________________
- **Website `rating`:** ________________________
- **Website `in_stock`:** ________________________
- **All 5 fields match?** [ ] Yes / [ ] No

#### Travel Book 3
- **From `books.json`:** `title`: `"See America: A Celebration of Our National Parks & Treasured Sites"` | `category`: `"Travel"` | `price`: `48.87` | `rating`: `3` | `in_stock`: `true`
- **Website `title`:** ________________________
- **Website `category`:** ________________________
- **Website `price`:** ________________________
- **Website `rating`:** ________________________
- **Website `in_stock`:** ________________________
- **All 5 fields match?** [ ] Yes / [ ] No

---

### Mystery (3 Books)

#### Mystery Book 1
- **From `books.json`:** `title`: `"Sharp Objects"` | `category`: `"Mystery"` | `price`: `47.82` | `rating`: `4` | `in_stock`: `true`
- **Website `title`:** ________________________
- **Website `category`:** ________________________
- **Website `price`:** ________________________
- **Website `rating`:** ________________________
- **Website `in_stock`:** ________________________
- **All 5 fields match?** [ ] Yes / [ ] No

#### Mystery Book 2
- **From `books.json`:** `title`: `"In a Dark, Dark Wood"` | `category`: `"Mystery"` | `price`: `19.63` | `rating`: `1` | `in_stock`: `true`
- **Website `title`:** ________________________
- **Website `category`:** ________________________
- **Website `price`:** ________________________
- **Website `rating`:** ________________________
- **Website `in_stock`:** ________________________
- **All 5 fields match?** [ ] Yes / [ ] No

#### Mystery Book 3
- **From `books.json`:** `title`: `"The Past Never Ends"` | `category`: `"Mystery"` | `price`: `56.5` | `rating`: `4` | `in_stock`: `true`
- **Website `title`:** ________________________
- **Website `category`:** ________________________
- **Website `price`:** ________________________
- **Website `rating`:** ________________________
- **Website `in_stock`:** ________________________
- **All 5 fields match?** [ ] Yes / [ ] No

---

### Science (3 Books)

#### Science Book 1
- **From `books.json`:** `title`: `"The Most Perfect Thing: Inside (and Outside) a Bird's Egg"` | `category`: `"Science"` | `price`: `42.96` | `rating`: `4` | `in_stock`: `true`
- **Website `title`:** ________________________
- **Website `category`:** ________________________
- **Website `price`:** ________________________
- **Website `rating`:** ________________________
- **Website `in_stock`:** ________________________
- **All 5 fields match?** [ ] Yes / [ ] No

#### Science Book 2
- **From `books.json`:** `title`: `"Immunity: How Elie Metchnikoff Changed the Course of Modern Medicine"` | `category`: `"Science"` | `price`: `57.36` | `rating`: `5` | `in_stock`: `true`
- **Website `title`:** ________________________
- **Website `category`:** ________________________
- **Website `price`:** ________________________
- **Website `rating`:** ________________________
- **Website `in_stock`:** ________________________
- **All 5 fields match?** [ ] Yes / [ ] No

#### Science Book 3
- **From `books.json`:** `title`: `"Sorting the Beef from the Bull: The Science of Food Fraud Forensics"` | `category`: `"Science"` | `price`: `44.74` | `rating`: `4` | `in_stock`: `true`
- **Website `title`:** ________________________
- **Website `category`:** ________________________
- **Website `price`:** ________________________
- **Website `rating`:** ________________________
- **Website `in_stock`:** ________________________
- **All 5 fields match?** [ ] Yes / [ ] No

---

## 3. Corrections Made

*(List any discrepancies found during manual verification and the fixes applied to `books.json`, or write "None" once verified.)*

- Pending manual review.

---

## 4. Final Verification Status

- **Status:** Pending manual verification
- **Verified by:** ________________________
- **Date:** ________________________
