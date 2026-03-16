# Ekantipur Scraper

A Python-based web scraper for the Ekantipur news website, extracting top entertainment news articles and the daily cartoon.

## Features

- Scrapes the top 5 entertainment news articles from https://ekantipur.com/entertainment
- Extracts article titles, image URLs, categories, and authors
- Scrapes the daily cartoon with title, image, and author
- Outputs data to `output.json` in JSON format
- Uses Playwright for browser automation to handle dynamic content

## Requirements

- Python 3.14+
- Playwright
- uv (for dependency management)

## Installation

1. Install uv if not already installed.
2. Clone or download the project.
3. Install dependencies:
   ```
   uv install
   ```

## Usage

Run the scraper:
```
uv run python scraper.py
```

The script will launch a browser, scrape the data, and save it to `output.json`.

For debugging, the browser runs in headless mode by default. To see the browser window, edit `scraper.py` and set `headless=False` in the browser launch.

## Output Format

The `output.json` file contains:
- `entertainment_news`: List of 5 articles with title, image_url, category, author
- `cartoon_of_the_day`: Object with title, image_url, author

Categories are normalized to "Entertainment" or "Bollywood" based on the scraped labels.

## Notes

- The scraper waits for lazy-loaded images to ensure all data is captured.
- No hardcoded data; all information is scraped from the website.
- Ensure internet connection and that the website structure hasn't changed.
