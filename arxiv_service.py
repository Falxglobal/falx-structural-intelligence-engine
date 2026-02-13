import requests
import xml.etree.ElementTree as ET

def fetch_arxiv():
    url = "http://export.arxiv.org/api/query?search_query=all:AI+enterprise&start=0&max_results=5"
    response = requests.get(url)

    root = ET.fromstring(response.content)
    results = []

    for entry in root.findall("{http://www.w3.org/2005/Atom}entry"):
        title = entry.find("{http://www.w3.org/2005/Atom}title").text
        results.append({"title": title})

    return results
