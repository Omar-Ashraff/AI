import requests
from bs4 import BeautifulSoup
import json
import time
import random

class NewsScraper:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }
        self.results = []

    def get_soup(self, url, retries=3):
        for i in range(retries):
            try:
                response = requests.get(url, headers=self.headers, timeout=15, verify=False) # Disable verify for Al Jazeera SSL issues
                response.raise_for_status()
                return BeautifulSoup(response.content, 'html.parser')
            except Exception as e:
                print(f"Attempt {i+1} failed for {url}: {e}")
                time.sleep(2 ** i)
        return None

    def scrape_bbc(self):
        print("Scraping BBC News...")
        base_url = "https://www.bbc.com"
        news_url = f"{base_url}/news"
        soup = self.get_soup(news_url)
        if not soup:
            return

        # Find article links
        links = set()
        for a in soup.find_all('a', href=True):
            href = a['href']
            if '/news/articles/' in href:
                full_url = base_url + href if href.startswith('/') else href
                links.add(full_url)
        
        print(f"Found {len(links)} BBC articles. Scraping top 5...")
        for url in list(links)[:5]:
            self.scrape_article(url, site="BBC")
            time.sleep(random.uniform(1, 2))

    def scrape_aljazeera(self):
        print("Scraping Al Jazeera...")
        base_url = "https://www.aljazeera.com"
        news_url = f"{base_url}/news/"
        soup = self.get_soup(news_url)
        if not soup:
            return

        # Find article links
        links = set()
        for a in soup.find_all('a', href=True):
            href = a['href']
            if '/news/20' in href and not href.endswith('/news/'):
                full_url = base_url + href if href.startswith('/') else href
                links.add(full_url)
        
        print(f"Found {len(links)} Al Jazeera articles. Scraping top 5...")
        for url in list(links)[:5]:
            self.scrape_article(url, site="Al Jazeera")
            time.sleep(random.uniform(1, 2))

    def scrape_article(self, url, site):
        print(f"  - Scraping: {url}")
        soup = self.get_soup(url)
        if not soup:
            return

        title = soup.find('h1')
        title_text = title.get_text(strip=True) if title else "No Title"

        # Content extraction based on site
        paragraphs = []
        if site == "BBC":
            # BBC often uses specific data-component for text
            content_divs = soup.find_all('div', {'data-component': 'text-block'})
            if content_divs:
                for div in content_divs:
                    p = div.find('p')
                    if p:
                        paragraphs.append(p.get_text(strip=True))
            else:
                # Fallback to general p tags in main
                main = soup.find('main')
                if main:
                    for p in main.find_all('p'):
                        paragraphs.append(p.get_text(strip=True))
        
        elif site == "Al Jazeera":
            content_div = soup.find('div', class_='wysiwyg--all-content')
            if content_div:
                for p in content_div.find_all('p'):
                    paragraphs.append(p.get_text(strip=True))
            else:
                # Fallback
                for p in soup.find_all('p'):
                    # Filter out short or irrelevant paragraphs
                    text = p.get_text(strip=True)
                    if len(text) > 50:
                        paragraphs.append(text)

        body_text = "\n\n".join(paragraphs)
        
        if title_text != "No Title" and body_text:
            self.results.append({
                "site": site,
                "url": url,
                "title": title_text,
                "body": body_text
            })

    def save_data(self, filename="scraped_news.json"):
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.results, f, ensure_ascii=False, indent=4)
        print(f"Successfully saved {len(self.results)} articles to {filename}")

if __name__ == "__main__":
    scraper = NewsScraper()
    scraper.scrape_bbc()
    scraper.scrape_aljazeera()
    scraper.save_data()
