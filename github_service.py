import requests

def fetch_github():
    url = "https://api.github.com/search/repositories?q=AI+enterprise&sort=stars&order=desc&per_page=10"
    response = requests.get(url)
    data = response.json()

    results = []
    for repo in data.get("items", []):
        results.append({
            "name": repo["full_name"],
            "stars": repo["stargazers_count"],
            "description": repo["description"] or ""
        })

    return results
