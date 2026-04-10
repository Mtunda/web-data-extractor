import json
from scraper import fetch_page
from parser import parse_html
from exporter import save_data

def build_url(base_url, page_param, page):
    if "?" in base_url:
        return f"{base_url}&{page_param}={page}"
    return f"{base_url}?{page_param}={page}"

def main():
    with open("config.json") as f:
        config = json.load(f)

    all_data = []

    if config["pagination"]["enabled"]:
        for page in range(
            config["pagination"]["start"],
            config["pagination"]["end"] + 1
        ):
            url = build_url(
                config["base_url"],
                config["pagination"]["page_param"],
                page
            )
            print(f"Scraping: {url}")

            html = fetch_page(url)
            if html:
                data = parse_html(html, config["selectors"])
                all_data.extend(data)
    else:
        html = fetch_page(config["base_url"])
        if html:
            all_data = parse_html(html, config["selectors"])

    save_data(all_data)

if __name__ == "__main__":
    main()

