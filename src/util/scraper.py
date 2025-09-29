from langchain_community.document_loaders import WebBaseLoader

urls = ["https://lucidmotors.com/knowledge",
                "https://lucidmotors.com/knowledge/vehicles/air/the-basics/lucid-air-essentials",
                "https://www.wellsfargo.com/help/"
    ]
loader = WebBaseLoader(urls)
docs = loader.load()

# Print or inspect the content
print(docs[0].page_content)