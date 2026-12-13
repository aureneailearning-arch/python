import requests
from bs4 import BeautifulSoup

def scrape(url):
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers, timeout=10) # get the data from website
   

    soup = BeautifulSoup(response.text, "html.parser")

    return {
        "title": soup.title.get_text(strip=True) if soup.title else "",
        "headings": [h.get_text(strip=True) for h in soup.find_all(["h1", "h2", "h3"])],
        "paragraphs": [p.get_text(strip=True) for p in soup.find_all("p")],
        "links": [a["href"] for a in soup.find_all("a", href=True)],
    }


if __name__ == "__main__":
    url = input("Enter URL: ")
    data = scrape(url)

    print("Title:", data["title"])
    print(paragraphs := data["headings"]) 
    