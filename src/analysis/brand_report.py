import json
import pandas as pd
from collections import defaultdict

def load_data(file_path):
    # loading the data into products
    with open(file_path, 'r') as f:
        products = json.load(f)
    return products

def calculate_brand_averages(product_list):
    # When a new key appear, automatically create an empty list for it
    brand_min_prices = defaultdict(list)
    brand_max_prices = defaultdict(list)

    for product in product_list:
        brand = product['brand']
        brand_min_prices[brand].append(product['price_min'])
        brand_max_prices[brand].append(product['price_max'])
    
    final_averages = {}
    for brand in brand_min_prices:
        final_averages[brand] = {
            'avg_min_price': sum(brand_min_prices[brand]) / len(brand_min_prices[brand]),
            'avg_max_price': sum(brand_max_prices[brand]) / len(brand_max_prices[brand])
        }

    return final_averages

def display_report(final_averages):
    print("BeautiMetrics: Average Price by Band")

    # 1. Sort the dictionary