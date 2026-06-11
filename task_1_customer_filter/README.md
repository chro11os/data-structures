# Freelance Job #1: VIP Customer Filter for GlowUp Cosmetics

**From**: Jessica Chen (Marketing Director, GlowUp Cosmetics)  
**Subject**: Need a Python script to filter our VIP list from CSV  

Hi! 

We have a weekly export of our customer list in CSV format (I've attached a sample file `customers.csv` for you). 

We are planning an exclusive promo for our VIP customers in **North America** and **Europe**. We define a VIP customer as someone who:
1. Is currently **active** (`active` column is `true`).
2. Has spent **$100 or more** in total (`total_spent` column).

Can you write a clean, simple Python script that:
- Reads the `customers.csv` file.
- Filters out everyone who doesn't meet the VIP criteria (active, spent >= 100, and from North America or Europe).
- Outputs the results into a new CSV file called `vip_customers.csv` containing only the columns: `name`, `email`, and `total_spent`.
- Prints a short summary in the console showing the total number of VIPs found and their total combined spend.

We're on a tight deadline so a simple script called `filter_vip.py` that we can run from the terminal would be perfect.

Thanks,
Jessica
