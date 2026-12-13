from scraper import scrape
from gemini_llm import summarize


url="https://en.wikipedia.org/wiki/Tata_Motors"

data = scrape(url)

paragraphs = data["paragraphs"]

summarized_data = summarize("\n".join(paragraphs))

print("Summarized data is:\n", summarized_data)


