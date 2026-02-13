import httpx

GITHUB_API_URL = "https://api.github.com/search/repositories"

async def fetch_github():
    params = {
        "q": "AI enterprise OR AI infrastructure",
        "sort": "stars",
        "order": "desc",
        "per_page": 10
    }

    async with httpx.AsyncClient() as client:
        response = await client.get(GITHUB_API_URL, params=params)
        data = response.json()

    items = []

    for repo in data.get("items", []):
        items.append({
            "name": repo["full_name"],
            "stars": repo["stargazers_count"],
            "url": repo["html_url"],
            "description": repo.get("description", "")
        })

    return items
