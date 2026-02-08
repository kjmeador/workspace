import argparse
from typing import Optional
from football_manager.models import Team, Player, Coach
from football_manager import storage


def create_team(name: str) -> Team:
    return Team(name)


def prompt_player() -> Player:
    name = input("Player name: ")
    age = int(input("Age: "))
    position = input("Position: ")
    number = int(input("Number: "))
    return Player(name, age, position, number)


def prompt_coach() -> Coach:
    name = input("Coach name: ")
    age = int(input("Age: "))
    role = input("Role (e.g., Head Coach): ")
    return Coach(name, age, role)


def run_interactive(args: Optional[argparse.Namespace] = None):
    teams = {}
    print("Football Manager - interactive mode")
    while True:
        cmd = input("(manager) ").strip().lower()
        if cmd in ("quit", "exit"):
            break
        if cmd.startswith("create team"):
            _, _, name = cmd.partition("create team")
            name = name.strip() or input("Team name: ")
            teams[name] = create_team(name)
            print(f"Created team {name}")
            continue
        if cmd.startswith("add player"):
            _, _, rest = cmd.partition("add player")
            team_name = rest.strip() or input("Team name: ")
            team = teams.get(team_name)
            if not team:
                print("Team not found")
                continue
            player = prompt_player()
            try:
                team.add_player(player)
                print(f"Added player {player.name} to {team_name}")
            except ValueError as e:
                print(e)
            continue
        if cmd.startswith("add coach"):
            _, _, rest = cmd.partition("add coach")
            team_name = rest.strip() or input("Team name: ")
            team = teams.get(team_name)
            if not team:
                print("Team not found")
                continue
            coach = prompt_coach()
            team.add_coach(coach)
            print(f"Added coach {coach.name} to {team_name}")
            continue
        if cmd.startswith("list"):
            for name, t in teams.items():
                print(t)
            continue
        if cmd.startswith("show"):
            _, _, team_name = cmd.partition("show")
            team_name = team_name.strip() or input("Team name: ")
            team = teams.get(team_name)
            if not team:
                print("Team not found")
                continue
            print(team)
            print("Players:")
            for p in team.players:
                display_stats = {
                    "touchdowns": p.stats.get("goals", 0),
                    "tackles": p.stats.get("assists", 0),
                    "games": p.stats.get("games", 0),
                }
                print(f" - {p.number}: {p.name} ({p.position}) {display_stats}")
            print("Coaches:")
            for c in team.coaches:
                print(f" - {c.name} ({c.role})")
            continue
        if cmd.startswith("save"):
            _, _, rest = cmd.partition("save")
            team_name = rest.strip() or input("Team name: ")
            path = input("Path to save (e.g., team.json): ")
            team = teams.get(team_name)
            if not team:
                print("Team not found")
                continue
            storage.save_team(team, path)
            print(f"Saved {team_name} -> {path}")
            continue
        if cmd.startswith("load"):
            _, _, path = cmd.partition("load")
            path = path.strip() or input("Path to load (e.g., team.json): ")
            try:
                team = storage.load_team(path)
                teams[team.name] = team
                print(f"Loaded team {team.name}")
            except Exception as e:
                print("Failed to load:", e)
            continue
        print("Commands: create team <name>, add player <team>, add coach <team>, show <team>, list, save, load, quit")
