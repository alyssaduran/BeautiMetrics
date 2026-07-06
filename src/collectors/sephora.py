import asyncio
import json
from playwright.async_api import async_playwright
from bs4 import BeautifulSoup

async def collect_sephora_products(url):
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False, slow_mo=100)
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
        )
        page = await context.new_page()

        print("Opening Sephora...")
        await page.goto(url, wait_until="domcontentloaded", timeout=90000)

        # Wait longer for initial render
        await page.wait_for_timeout(10000)

        # Aggressive scrolling to trigger lazy loading
        print("Scrolling to load products...")
        for i in range(15):
            await page.mouse.wheel(0, 2000)
            await page.wait_for_timeout(2000)
            
            # Check how many products we have so far
            cards = await page.query_selector_all('div[class*="ProductTile-content"]')
            print(f"Scroll {i+1}: Found {len(cards)} products so far...")

        # Final wait
        await page.wait_for_timeout(3000)

        # Get the full page HTML
        content = await page.content()
        soup = BeautifulSoup(content, "html.parser")

        # Extract product cards
        product_cards = soup.find_all("div", class_=lambda x: x and "ProductTile-content" in x)
        print(f"\nTotal products found: {len(product_cards)}")

        products = []
        for card in product_cards:
            try:
                text = card.get_text(separator="|", strip=True)
                parts = text.split("|")
                
                # Print raw parts so we can see the structure
                print(f"Raw: {parts[:5]}")
                
                if len(parts) >= 2:
                    products.append({
                        "brand": parts[0] if parts else "",
                        "name": parts[1] if len(parts) > 1 else "",
                        "raw_text": text,
                        "source": "sephora"
                    })
            except Exception as e:
                print(f"Error parsing card: {e}")
                continue

        # Save to JSON
        with open("raw_products.json", "w") as f:
            json.dump(products, f, indent=4)

        print(f"\nSaved {len(products)} products to raw_products.json")
        await browser.close()

if __name__ == "__main__":
    url = "https://www.sephora.com/shop/moisturizing-cream-oils-mists"
    asyncio.run(collect_sephora_products(url))