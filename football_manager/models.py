from __future__ import annotations
from typing import List, Dict, Any


class Person:
    def __init__(self, name: str, age: int):
        self._name = name
        self._age = int(age)

    @property
    def name(self) -> str:
        return self._name

    @property
    def age(self) -> int:
        return self._age

    def to_dict(self) -> Dict[str, Any]:
        return {"type": self.__class__.__name__, "name": self._name, "age": self._age}

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(name={self._name!r}, age={self._age!r})"


class Player(Person):
    def __init__(self, name: str, age: int, position: str, number: int):
        super().__init__(name, age)
        self.position = position
        self.number = int(number)
        # canonical stat names: goals and assists
        self._stats: Dict[str, int] = {"games": 0, "goals": 0, "assists": 0}

    def record_game(self, *, goals: int = 0, assists: int = 0, touchdowns: int = 0, tackles: int = 0):
        """Record a game.

        Accepts either `goals`/`assists` (canonical) or the legacy aliases
        `touchdowns`/`tackles`. Values are summed into the canonical keys.
        """
        self._stats["games"] += 1
        # prefer explicit canonical args if provided, otherwise fall back to aliases
        g = int(goals) if goals else int(touchdowns)
        a = int(assists) if assists else int(tackles)
        self._stats["goals"] += g
        self._stats["assists"] += a

    @property
    def stats(self) -> Dict[str, int]:
        return dict(self._stats)

    def to_dict(self) -> Dict[str, Any]:
        d = super().to_dict()
        d.update({"position": self.position, "number": self.number, "stats": self._stats})
        return d


class Coach(Person):
    def __init__(self, name: str, age: int, role: str):
        super().__init__(name, age)
        self.role = role

    def to_dict(self) -> Dict[str, Any]:
        d = super().to_dict()
        d.update({"role": self.role})
        return d


class Team:
    def __init__(self, name: str):
        self.name = name
        self._players: List[Player] = []
        self._coaches: List[Coach] = []

    def add_player(self, player: Player):
        if any(p.number == player.number for p in self._players):
            raise ValueError(f"Player number {player.number} already in team")
        self._players.append(player)

    def remove_player(self, number: int):
        self._players = [p for p in self._players if p.number != int(number)]

    def add_coach(self, coach: Coach):
        self._coaches.append(coach)

    def remove_coach(self, name: str):
        self._coaches = [c for c in self._coaches if c.name != name]

    @property
    def players(self) -> List[Player]:
        return list(self._players)

    @property
    def coaches(self) -> List[Coach]:
        return list(self._coaches)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "players": [p.to_dict() for p in self._players],
            "coaches": [c.to_dict() for c in self._coaches],
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Team":
        t = cls(data["name"])
        for p in data.get("players", []):
            pl = Player(p["name"], p["age"], p.get("position", ""), p.get("number", 0))
            stats = p.get("stats")
            if isinstance(stats, dict):
                # normalize possible stat keys (touchdowns/tackles -> goals/assists)
                normalized: Dict[str, int] = {"games": 0, "goals": 0, "assists": 0}
                for k, v in stats.items():
                    if k == "touchdowns":
                        normalized["goals"] = int(v)
                    elif k == "tackles":
                        normalized["assists"] = int(v)
                    elif k in ("goals", "assists", "games"):
                        normalized[k] = int(v)
                pl._stats = normalized
            t.add_player(pl)
        for c in data.get("coaches", []):
            co = Coach(c["name"], c["age"], c.get("role", ""))
            t.add_coach(co)
        return t

    def __repr__(self) -> str:
        return f"Team(name={self.name!r}, players={len(self._players)}, coaches={len(self._coaches)})"
