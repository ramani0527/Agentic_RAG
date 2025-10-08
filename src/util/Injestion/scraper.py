import requests
from unstructured.partition.html import partition_html
from langchain.schema import Document


urls = [
    "https://lucidmotors.com/knowledge",
    "https://lucidmotors.com/knowledge/vehicles/air/the-basics/lucid-air-essentials",
    "https://www.wellsfargo.com/help/"
]


def scrape_urls(urls: list) -> list:
    docs = []
    for url in urls:
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            html_text = response.text
            elements = partition_html(text=html_text)

            page_docs = [
                Document(page_content=el.text, metadata={"type": el.category, "source": url})
                for el in elements if el.text and len(el.text.strip()) > 30
            ]
            docs.extend(page_docs)
        except Exception as e:
            print(f"Failed to scrape {url}: {e}")
    return docs
