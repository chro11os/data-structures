# Freelance Job #3: Automated Invoice Text Generator

**From**: Alex Rivers (Freelance Web Developer - Collaboration)  
**Subject**: Helper script to generate text invoices from JSON  

Hey,

I'm a fellow freelancer. I have a system that outputs invoice details in JSON format (e.g. `invoice_data.json`), but I need a clean text generator script (`generate_invoice.py`) to generate a readable invoice file that I can email directly to clients as raw text.

I need a Python script that reads the JSON file and generates a beautifully aligned text invoice called `invoice_INV-2026-0042.txt` (using the invoice number from the JSON).

The text file output should look exactly like this:

```
==================================================
                 INVOICE: INV-2026-0042           
==================================================
Date: 2026-06-05
Client: FitLife Gym Inc. (billing@fitlifegym.com)
--------------------------------------------------
Items:
- Website Maintenance (Monthly) x 1: $150.00
- SEO Consultation (Hours) x 4: $300.00
- Custom Contact Form Plugin x 1: $45.00
--------------------------------------------------
Subtotal: $495.00
Tax (8.0%): $39.60
Total Due: $534.60
==================================================
Thank you for your business!
```

Key calculations required:
- Calculate item total (`quantity` * `unit_price`).
- Calculate the Subtotal (sum of all item totals).
- Calculate Tax (Subtotal * `tax_rate`).
- Calculate Total Due (Subtotal + Tax).
- Output floats formatted with two decimal places (e.g., `$534.60`).

Let me know when you have this ready!

Cheers,
Alex
