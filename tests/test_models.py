import tempfile
from football_manager.models import Player, Coach, Team


def test_player_and_team():
    p = Player("Alice", 22, "Forward", 9)
    assert p.name == "Alice"
    assert p.position == "Forward"
    p.record_game(goals=2, assists=1)
    assert p.stats["games"] == 1
    assert p.stats["goals"] == 2

    t = Team("Tigers")
    t.add_player(p)
    assert len(t.players) == 1

    c = Coach("Bob", 45, "Head Coach")
    t.add_coach(c)
    assert len(t.coaches) == 1
