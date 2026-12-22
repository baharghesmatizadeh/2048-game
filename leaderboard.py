
import json
import os

LEADERBOARD_FILE = "leaderboard.json"


def load_leaderboard():
    if not os.path.exists(LEADERBOARD_FILE):
        return {}

    try:
        with open(LEADERBOARD_FILE, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return {}


def save_leaderboard(data):
    with open(LEADERBOARD_FILE, "w") as file:
        json.dump(data, file, indent=4)


def get_personal_best(name):
    data = load_leaderboard()
    return data.get(name, 0)


def update_score(name, score):
    data = load_leaderboard()

    old_score = data.get(name, 0)

    if score > old_score:
        data[name] = score
        save_leaderboard(data)
        return True

    return False


def get_top_players(limit=5):
    data = load_leaderboard()

    sorted_players = sorted(
        data.items(),
        key=lambda item: item[1],
        reverse=True
    )

    return sorted_players[:limit]
