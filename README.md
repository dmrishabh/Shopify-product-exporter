# Shopify Product Cloner & Exporter 🛍️

A Python tool to scrape product data from any Shopify store (via `products.json`) and convert it into a **Shopify-Import-Ready CSV**. 

This is useful for:
- Migrating data between stores.
- Backing up product data.
- Analyzing competitor product structures.

## 🚀 Features
- **Pagination Support:** Automatically loops through all pages of a store.
- **Variant Mapping:** Correctly maps sizes, colors, and prices to the Shopify CSV format.
- **Image Handling:** Handles multiple images per product.
- **Bypass Detection:** Uses browser headers to avoid basic bot blocking.

## 📦 Installation

1. Clone this repository:
   \`\`\`bash
   git clone https://github.com/YOUR-USERNAME/shopify-product-exporter.git
   cd shopify-product-exporter
   \`\`\`

2. Create a virtual environment (recommended):
   \`\`\`bash
   python3 -m venv venv
   source venv/bin/activate
   \`\`\`

3. Install dependencies:
   \`\`\`bash
   pip install -r requirements.txt
   \`\`\`

## 🛠️ Usage

Run the script and paste the target Shopify URL when prompted:

\`\`\`bash
python3 shopify_export_tool.py
\`\`\`

The script will generate \`shopify_import_ready.csv\`. You can upload this file directly to **Shopify Admin > Products > Import**.

## ⚠️ Disclaimer
This tool is for educational purposes and data migration of your own stores. Please respect the Terms of Service of any website you visit.
