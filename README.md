Web Title Scraper

This is a simple Python project I built as part of my internship task.
The goal was to automate a small repetitive task using Python.
I chose to build a web scraper that can read a list of URLs, extract their titles, and save the results.

✨ What it does

Reads a list of websites from urls.txt

Fetches each page and extracts the <title> tag

Saves the results into titles.txt

If any website fails to load, the error is saved separately in errors.txt

Uses cloudscraper so it works even on sites protected by Cloudflare

📂 Files in this project

scraper.py → main Python script

urls.txt → input file (list of URLs, one per line)

titles.txt → output file (titles of each site)

errors.txt → (optional) only created if there are issues

⚡ How to run

Make sure Python 3 is installed.

Install the required library:

pip install cloudscraper


Add your URLs in urls.txt (one per line).

Run the script:

python scraper.py


Check the results in titles.txt.

Example:
Input (urls.txt):

https://www.python.org/
https://www.wikipedia.org/
https://www.github.com/


Output (titles.txt):

https://www.python.org/ --> Welcome to Python.org
https://www.wikipedia.org/ --> Wikipedia
https://www.github.com/ --> GitHub · Build and ship software on a single, collaborative platform · GitHub

Future Ideas;

Save output in CSV or JSON format

Extract more than just titles (like meta descriptions)

Add retry logic for failed requests


Author;

This project was created by Qasim Asghar during my internship,
as part of a Python automation exercise. 