import httpx
from xml.etree import ElementTree

ARXIV_URL = "http://export.arxiv.org/api/query"


async def fetch_arxiv():
    query = "all:AI OR all:enterprise OR all:governance"
    params = {
        "search_query": query,
        "start": 0,
        "max_results": 5,
        "sortBy": "submittedDate",
        "sortOrder": "descending"
    }

    async with httpx.AsyncClient(timeout=10) as client:
        response = await client.get(ARXIV_URL, params=params)
        response.raise_for_status()

    root = ElementTree.fromstring(response.text)

    ns = {"atom": "http://www.w3.org/2005/Atom"}

    papers = []

    for entry in root.findall("atom:entry", ns):
        title = entry.find("atom:title", ns).text.strip()
        link = entry.find("atom:id", ns).text.strip()

        papers.append({
            "title": title,
            "link": link,
            "category": classify_category(title)
        })

    return papers


def classify_category(title: str) -> str:
    title_lower = title.lower()

    if "regulation" in title_lower:
        return "REGULAÇÃO"
    if "governance" in title_lower or "compliance" in title_lower:
        return "GOVERNANÇA"
    if "model" in title_lower:
        return "MODELOS"
    if "enterprise" in title_lower:
        return "ENTERPRISE MARKET"

    return "INFRASTRUCTURE"
