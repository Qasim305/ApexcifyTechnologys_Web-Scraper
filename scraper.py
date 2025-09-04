import cloudscraper
import re

scraper = cloudscraper.create_scraper()

def scrape_title(url: str) -> str:
    """Fetch and extract the title of a webpage (even Cloudflare-protected)."""
    try:
        response = scraper.get(url, timeout=10)
        response.raise_for_status()
        match = re.search(r"<title>(.*?)</title>", response.text, re.IGNORECASE | re.DOTALL)
        return match.group(1).strip() if match else "No title found."
    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    input_file = "urls.txt"
    titles_file = "titles.txt"
    errors_file = "errors.txt"

    try:
        with open(input_file, "r") as f:
            urls = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f" Input file '{input_file}' not found. Please create it with one URL per line.")
        exit(1)

    success_results = []
    error_results = []

    for url in urls:
        print(f"Scraping: {url}")
        title = scrape_title(url)
        if title.startswith("Error:"):
            error_results.append(f"{url} --> {title}")
        else:
            success_results.append(f"{url} --> {title}")

    # Save successes
    with open(titles_file, "w", encoding="utf-8") as f:
        for line in success_results:
            f.write(line + "\n")

    # Save errors
    if error_results:
        with open(errors_file, "w", encoding="utf-8") as f:
            for line in error_results:
                f.write(line + "\n")

    print(f"\nTitles extracted for {len(success_results)} sites and saved to '{titles_file}'.")
    if error_results:
        print(f"{len(error_results)} errors logged in '{errors_file}'.")
