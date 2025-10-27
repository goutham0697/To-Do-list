import json
from pathlib import Path
from typing import List, Dict, Any, Tuple

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "tasks.json"

def _ensure_file():
    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    if not DATA_PATH.exists():
        DATA_PATH.write_text(json.dumps({"last_id": 0, "tasks": []}, indent=2))

def load_db() -> Tuple[int, List[Dict[str, Any]]]:
    _ensure_file()
    obj = json.loads(DATA_PATH.read_text() or '{"last_id":0,"tasks":[]}')
    return obj.get("last_id", 0), obj.get("tasks", [])

def save_db(last_id: int, tasks: List[Dict[str, Any]]) -> None:
    _ensure_file()
    DATA_PATH.write_text(json.dumps({"last_id": last_id, "tasks": tasks}, indent=2))
