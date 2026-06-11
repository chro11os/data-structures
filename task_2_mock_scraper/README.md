# Freelance Job #2: Product Price Extractor for Retro Game Shop

**From**: Marcus Vance (Owner, Retro Game Shop)  
**Subject**: Quick HTML extraction task  

Hey there,

I saved one of our product catalog pages as a local HTML file (`mock_site.html`). I need to export all our **in-stock** games and their prices into a clean text file so I can copy-paste them into our newsletter.

Could you write a Python script (`extract_prices.py`) that does the following?
- Reads the local `mock_site.html` file (you don't need to do any real web requests, just read the local file!).
- Parses the HTML to find all products. (Tip: You can use standard string methods, regex, or a library like `BeautifulSoup` to target `<div class="product-card">`).
- Filters for items that are marked as "In Stock" (the `<span class="stock-status">` has to be "In Stock").
- Writes a file called `in_stock_inventory.txt` formatted like:
  ```
  PRODUCT INVENTORY REPORT
  ========================
  - Super Mario World (SNES): $45.99
  - The Legend of Zelda (NES): $59.99
  - Sonic the Hedgehog (Genesis): $29.99
  ```

Let me know how much time you need for this.

Best,
Marcus
