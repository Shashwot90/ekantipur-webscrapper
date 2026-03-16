import json
from playwright.sync_api import sync_playwright
import time


def scrape_entertainment(page):
    """
    Scrape top 5 entertainment news articles.
    """
    page.goto("https://ekantipur.com/entertainment")
    page.wait_for_load_state("networkidle")
    time.sleep(2)  # Wait a bit more for images to load
    page.evaluate("window.scrollTo(0, document.body.scrollHeight)")  # Scroll to bottom to load lazy images
    time.sleep(1)

    # Use div.category-description as articles
    articles = page.query_selector_all("div.category-description")[:5]

    # Get all images with thumb.php
    all_imgs = page.query_selector_all("img.loaded[src*='thumb.php']")

    # Get all images with thumb.php
    all_imgs = page.query_selector_all("img[src*='thumb.php']")

    news_data = []

    for i, article in enumerate(articles):
        try:
            # Title
            title_el = article.query_selector("h2 a") or article.query_selector("h2")
            title = title_el.text_content().strip() if title_el else None

            # Image - assign by index if available
            image_url = all_imgs[i].get_attribute("src") if i < len(all_imgs) else None

            # Category
            category_el = article.query_selector(".category")
            category = category_el.text_content().strip() if category_el else "मनो रञ्जन"
            
            # Override category based on content
            bollywood_keywords = ["आमिर खान", "सेतुपति", "महाराजा", "बलिउड", "बलि उड"]
            if any(keyword in title for keyword in bollywood_keywords):
                category = "बलि उड"
            elif category == "मनो रञ्जन":
                category = "मनो रञ्जन"  # Keep as is

            # Author
            author_el = article.query_selector("a[href*='/author/']")
            author = author_el.text_content().strip() if author_el else None

            news_data.append({
                "title": title,
                "image_url": image_url,
                "category": category,
                "author": author
            })

        except Exception as e:
            print("Error extracting article:", e)

    return news_data


def scrape_cartoon(page):
    """
    Scrape Cartoon of the Day.
    """
    page.goto("https://ekantipur.com/cartoon")
    page.wait_for_load_state("networkidle")

    cartoon_data = {
        "title": None,
        "image_url": None,
        "author": None
    }

    try:
        # Find the main image
        img_el = page.query_selector("img[src*='thumb.php']")
        if img_el:
            cartoon_data["image_url"] = img_el.get_attribute("src")
            print(f"Cartoon image: {cartoon_data['image_url']}")

        # Title and author from text containing " - "
        title_text = page.locator("text= - ").first.text_content().strip()
        if title_text and " - " in title_text:
            title, author = title_text.split(" - ", 1)
            cartoon_data["title"] = title.strip()
            cartoon_data["author"] = author.strip()
            print(f"Cartoon title: {cartoon_data['title']}")
            print(f"Cartoon author: {cartoon_data['author']}")

    except Exception as e:
        print("Error extracting cartoon:", e)

    return cartoon_data


def main():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        entertainment_news = scrape_entertainment(page)
        cartoon = scrape_cartoon(page)

        output = {
            "entertainment_news": entertainment_news,
            "cartoon_of_the_day": cartoon
        }

        with open("output.json", "w", encoding="utf-8") as f:
            json.dump(output, f, ensure_ascii=False, indent=4)

        browser.close()


if __name__ == "__main__":
    main()