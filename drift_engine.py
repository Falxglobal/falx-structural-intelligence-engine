from datetime import datetime
import json

def calculate_drift(github_data):
    total_stars = sum(repo["stars"] for repo in github_data)
    volume = len(github_data)

    drift_score = min(100, int((total_stars / 1000) + volume * 5))

    if drift_score < 30:
        level = "LOW"
    elif drift_score < 70:
        level = "MODERATE"
    else:
        level = "HIGH"

    return drift_score, level


def save_history(score):
    timestamp = datetime.utcnow().isoformat()

    entry = {
        "timestamp": timestamp,
        "drift": score
    }

    try:
        with open("data/history.json", "r") as f:
            history = json.load(f)
    except:
        history = []

    history.append(entry)

    with open("data/history.json", "w") as f:
        json.dump(history[-100:], f)
