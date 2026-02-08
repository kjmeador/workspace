# Football Team Manager (OOP example)

Small Python app demonstrating OOP principles for managing football teams, players and coaches.

Quick start

1. Create a virtualenv and install test requirements:

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

2. Run interactive manager:

```bash
python main.py
```

Commands available in the prompt:
- `create team <name>`
- `add player <team>`
- `add coach <team>`
- `show <team>`
- `list`
- `save` / `load`
- `quit`

Run tests with `pytest`.
