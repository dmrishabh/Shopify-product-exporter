import requests
import pandas as pd
import time
import re

def get_products(base_url):
    """
    Fetches all products from the Shopify products.json endpoint using pagination.
    """
    products = []
    page = 1
    
    # Clean the URL to ensure it doesn't have trailing slashes
    base_url = base_url.rstrip('/')
    
    print(f"[*] Connecting to {base_url}...")
    
    # User-Agent to mimic a real browser (bypasses basic bot blocks)
    headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }

    while True:
        try:
            url = f"{base_url}/products.json?limit=250&page={page}"
            response = requests.get(url, headers=headers, timeout=10)
            
            if response.status_code != 200:
                # If 404 or 403, we likely hit the end or a block
                break
                
            data = response.json()
            page_products = data.get('products', [])
            
            if not page_products:
                break  # No more products found
            
            products.extend(page_products)
            print(f"[+] Page {page}: Found {len(page_products)} products...")
            page += 1
            time.sleep(1) # Sleep to avoid rate limiting
            
        except Exception as e:
            print(f"[!] Stopping at page {page} due to: {e}")
            break
            
    print(f"[*] Total products fetched: {len(products)}")
    return products

def transform_to_shopify_csv(products_json):
    """
    Transforms raw JSON data into Shopify Import CSV structure.
    """
    rows = []

    for product in products_json:
        handle = product.get('handle')
        title = product.get('title')
        body = product.get('body_html')
        vendor = product.get('vendor')
        product_type = product.get('product_type')
        tags = ", ".join(product.get('tags', []))
        
        # Get Images
        images = product.get('images', [])
        image_urls = [img['src'] for img in images]
        
        # Get Options (Size, Color, etc.)
        options = product.get('options', [])
        option1_name = options[0]['name'] if len(options) > 0 else "Title"
        option2_name = options[1]['name'] if len(options) > 1 else None
        option3_name = options[2]['name'] if len(options) > 2 else None

        # Process Variants
        # If no variants exist (rare), create a dummy one
        variants = product.get('variants', [])
        if not variants:
            variants = [{}]

        for i, variant in enumerate(variants):
            row = {
                'Handle': handle,
                'Title': title if i == 0 else "", # Title only needed on first row
                'Body (HTML)': body if i == 0 else "",
                'Vendor': vendor if i == 0 else "",
                'Type': product_type if i == 0 else "",
                'Tags': tags if i == 0 else "",
                'Published': 'TRUE',
                'Option1 Name': option1_name,
                'Option1 Value': variant.get('option1'),
                'Option2 Name': option2_name,
                'Option2 Value': variant.get('option2'),
                'Option3 Name': option3_name,
                'Option3 Value': variant.get('option3'),
                'Variant SKU': variant.get('sku'),
                'Variant Grams': variant.get('grams'),
                'Variant Inventory Qty': 100, 
                'Variant Inventory Policy': 'deny',
                'Variant Fulfillment Service': 'manual',
                'Variant Price': variant.get('price'),
                'Variant Compare At Price': variant.get('compare_at_price'),
                'Variant Requires Shipping': 'TRUE',
                'Variant Taxable': 'TRUE',
                'Image Src': image_urls[i] if i < len(image_urls) else "",
                'Image Position': i + 1 if i < len(image_urls) else "",
                'Image Alt Text': title if i < len(image_urls) else "",
                'Gift Card': 'FALSE',
            }
            rows.append(row)

        # If there are more images than variants, add extra rows for the remaining images
        if len(image_urls) > len(variants):
            for k in range(len(variants), len(image_urls)):
                row = {
                    'Handle': handle,
                    'Image Src': image_urls[k],
                    'Image Position': k + 1,
                    'Image Alt Text': title
                }
                rows.append(row)

    return rows

if __name__ == "__main__":
    target_url = input("Enter the Shopify URL (e.g., https://site.com): ").strip()
    
    # Get Data
    raw_data = get_products(target_url)
    
    if raw_data:
        # Transform Data
        csv_data = transform_to_shopify_csv(raw_data)
        
        # Save to CSV
        df = pd.DataFrame(csv_data)
        filename = 'shopify_import_ready.csv'
        df.to_csv(filename, index=False)
        
        print(f"\n[SUCCESS] Saved {len(csv_data)} rows to {filename}")
        print("You can now go to Shopify Admin > Products > Import and upload this file.")
    else:
        print("No data found or site blocked.")
