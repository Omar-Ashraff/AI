# News Scraper Architecture - Phase 1

## Goal
Scrape news articles (URL, Title, Body) from BBC and Al Jazeera using Python and BeautifulSoup.

## Target Sites & Selectors

### 1. BBC News
- **Base URL:** `https://www.bbc.com/news`
- **Article Link Selector:** `a[href*="/news/articles/"]` or `a[href*="/news/live/"]`
- **Title Selector:** `h1`
- **Body Selector:** `div[data-component="text-block"] p` or `main p`

### 2. Al Jazeera
- **Base URL:** `https://www.aljazeera.com/news/`
- **Article Link Selector:** `a.u-clickable-card__link` or `a[href*="/news/20"]`
- **Title Selector:** `h1`
- **Body Selector:** `div.wysiwyg--all-content p`

## Implementation Strategy
1. **Request:** Use `requests` with a User-Agent header.
2. **Parsing:** Use `BeautifulSoup` with `lxml` or `html.parser`.
3. **Data Structure:** List of dictionaries: `{"url": ..., "title": ..., "body": ...}`.
4. **Storage:** Save to `scraped_news.json`.
5. **Error Handling:** Try-except blocks for request failures and missing tags.
6. **Politeness:** Small delays between requests.
