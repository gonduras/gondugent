# tools/google_tools.py

import os
import requests

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
GOOGLE_CX = os.getenv("GOOGLE_CX")

def google_search(query: str, max_results: int = 5) -> str:
    """
    Google Custom Search API.
    Requires GOOGLE_API_KEY and GOOGLE_CX environment variables.
    """
    if not GOOGLE_API_KEY or not GOOGLE_CX:
        return "[google_tools] Missing GOOGLE_API_KEY or GOOGLE_CX environment variables."

    url = "https://www.googleapis.com/customsearch/v1"
    params = {
        "key": GOOGLE_API_KEY,
        "cx": GOOGLE_CX,
        "q": query,
        "num": max_results
    }

    try:
        r = requests.get(url, params=params, timeout=10)
        data = r.json()
    except Exception as e:
        return f"[google_tools] Error: {e}"

    items = data.get("items", [])
    if not items:
        return f"[google_tools] No results for: {query}"

    output = [f"[google_tools] Results for '{query}':"]
    for item in items:
        title = item.get("title")
        snippet = item.get("snippet")
        link = item.get("link")
        output.append(f"\n• {title}\n  {snippet}\n  {link}")

    return "\n".join(output)
