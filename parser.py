from bs4 import BeautifulSoup

def parse_html(html, selectors):
    soup = BeautifulSoup(html, "lxml")
    data = []

    items = soup.select(selectors["container"])

    for item in items:
        record = {}

        for key, selector in selectors.items():
            if key == "container":
                continue

            try:
                if "::attr(" in selector:
                    tag, attr = selector.split("::attr(")
                    attr = attr.replace(")", "")
                    element = item.select_one(tag)
                    record[key] = element[attr] if element else None
                else:
                    element = item.select_one(selector)
                    record[key] = element.get_text(strip=True) if element else None
            except Exception:
                record[key] = None

        data.append(record)

    return data
