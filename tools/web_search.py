import requests
from bs4 import BeautifulSoup

def ddg_html_search(query: str):
    url = "https://duckduckgo.com/html/"
    params = {"q": query}
    r = requests.post(url, data=params)
    soup = BeautifulSoup(r.text, "html.parser")

    results = []
    for a in soup.select(".result__a"):
        title = a.get_text()
        link = a["href"]
        results.append({"title": title, "url": link})

    return results
