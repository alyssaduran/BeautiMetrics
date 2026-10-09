import json
import re

def clean_price(price_str):
    """Turns '$25.00 - $93.00' into (25.0, 93.0)"""
    prices = re.findall(r'\d+\.\d+', price_str)
    prices = [float(p) for p in prices]
    if len(prices) == 1:
        return prices[0], prices[0]
    elif len(prices) >= 2:
        return prices[0], prices[1]
    return 0.0, 0.0

def clean_reviews(review_str):
    """Turns '4.3K' into 4300 and '279' into 279"""
    review_str = review_str.replace(',', '').upper()
    if 'K' in review_str:
        number = float(review_str.replace('K', ''))
        return int(number * 1000)
    try:
        return int(review_str)
    except:
        return 0

def clean_data():
    with open('data/raw/raw_products.json', 'r') as f:
        products = json.load(f)

    cleaned_products = []
    for p in products:
        # Note: In your raw data, 'parts' were brand, name, reviews, price
        # We need to extract them from your raw 'text' or your dict keys
        # For now, let's assume we are using the dictionary keys
        
        raw_price = p.get('raw_text').split('|')[-1] # Grabbing last part
        raw_reviews = p.get('raw_text').split('|')[-2] # Grabbing second to last
        
        price_min, price_max = clean_price(raw_price)
        review_count = clean_reviews(raw_reviews)
        
        p['price_min'] = price_min
        p['price_max'] = price_max
        p['review_count'] = review_count
        cleaned_products.append(p)

    with open('data/processed/cleaned_products.json', 'w') as f:
        json.dump(cleaned_products, f, indent=4)
        
    print(f"Cleaned {len(cleaned_products)} products. Check data/processed/!")

if __name__ == "__main__":
    clean_data()