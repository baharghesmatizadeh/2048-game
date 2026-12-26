
import json
import os

LEADERBOARD_FILE = "leaderboard.json"


def load_leaderboard():
    if not os.path.exists(LEADERBOARD_FILE):
        return {}

    try:
        with open(LEADERBOARD_FILE, "r") as file:
            raw_data = json.load(file)
    except (json.JSONDecodeError, OSError):
        return {}

    data = {}
    changed = False

    for name, value in raw_data.items():

        # Convert the old format to the new format
        if isinstance(value, (int, float)):
            data[name] = {
                "best_score": int(value),
                "unlocked_tiles": [],
                "games_played": 1
            }
            changed = True

        elif isinstance(value, dict):
            data[name] = {
                "best_score": value.get("best_score", 0),
                "unlocked_tiles": value.get("unlocked_tiles", []),
                "games_played": value.get("games_played", 0)
            }

        else:
            changed = True

    if changed:
        save_leaderboard(data)

    return data


def save_leaderboard(data):
    with open(LEADERBOARD_FILE, "w") as file:
        json.dump(data, file, indent=4)


def get_player_data(name):
    data = load_leaderboard()

    return data.get(name, {
        "best_score": 0,
        "unlocked_tiles": [],
        "games_played": 0
    })


def get_personal_best(name):
    return get_player_data(name)["best_score"]


def start_session(name):
    data = load_leaderboard()

    if name not in data:
        data[name] = {
            "best_score": 0,
            "unlocked_tiles": [],
            "games_played": 0
        }

    player = data[name]

    first_session = player["games_played"] == 0

    player["games_played"] += 1

    save_leaderboard(data)

    return first_session


def get_unlocked_tiles(name):
    return get_player_data(name)["unlocked_tiles"]


def unlock_tile(name, tile_value):
    data = load_leaderboard()

    if name not in data:
        data[name] = {
            "best_score": 0,
            "unlocked_tiles": [],
            "games_played": 0
        }

    player = data[name]

    if tile_value in player["unlocked_tiles"]:
        return False

    player["unlocked_tiles"].append(tile_value)
    player["unlocked_tiles"].sort()

    save_leaderboard(data)

    return True


def update_score(name, score):
    data = load_leaderboard()

    if name not in data:
        data[name] = {
            "best_score": 0,
            "unlocked_tiles": [],
            "games_played": 0
        }

    player = data[name]

    if score > player["best_score"]:
        player["best_score"] = score
        save_leaderboard(data)
        return True

    return False


def get_top_players(limit=5):
    data = load_leaderboard()

    sorted_players = sorted(
        data.items(),
        key=lambda item: item[1]["best_score"],
        reverse=True
    )

    return [
        (name, player["best_score"])
        for name, player in sorted_players[:limit]
    ]
