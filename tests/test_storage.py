import json
import os
from football_manager.models import Team, Player, Coach
from football_manager import storage


def test_save_and_load(tmp_path):
    t = Team("Lions")
    t.add_player(Player("Eve", 20, "Mid", 8))
    t.add_coach(Coach("Sam", 50, "Manager"))
    path = tmp_path / "team.json"
    storage.save_team(t, str(path))
    assert path.exists()
    loaded = storage.load_team(str(path))
    assert loaded.name == t.name
    assert len(loaded.players) == 1
    assert len(loaded.coaches) == 1
