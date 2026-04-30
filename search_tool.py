try:
    from googlesearch import search
except ImportError:
    # Fallback or placeholder if library not installed yet
    def search(query, num_results=2):
        return []

import requests
from bs4 import BeautifulSoup

def web_search(query: str) -> str:
    """
    Searches the web for documentation or troubleshooting tips.
    """
    print(f"[SEARCHING] {query}...")
    try:
        search_results = search(query, num_results=3)
        combined_text = ""
        
        count = 0
        for url in search_results:
            if count >= 2: break
            try:
                response = requests.get(url, timeout=5)
                soup = BeautifulSoup(response.text, 'html.parser')
                # Extract text from paragraphs
                paragraphs = soup.find_all('p')
                text = " ".join([p.get_text() for p in paragraphs[:10]]) # Get first 10 paragraphs
                combined_text += f"\nSource: {url}\nContent: {text[:1000]}...\n"
                count += 1
            except:
                continue
        
        return combined_text if combined_text else "No useful information found on the web."
    except Exception as e:
        return f"Web search failed: {str(e)}"

if __name__ == "__main__":
    print(web_search("MikroTik OSPF neighbor state Init"))
