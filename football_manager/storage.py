import json
from typing import Dict, Any
from football_manager.models import Team


def save_team(team: Team, path: str) -> None:
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(team.to_dict(), fh, indent=2)


def load_team(path: str) -> Team:
    with open(path, "r", encoding="utf-8") as fh:
        data: Dict[str, Any] = json.load(fh)
    return Team.from_dict(data)
