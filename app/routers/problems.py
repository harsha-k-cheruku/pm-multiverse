import json
from pathlib import Path
from fastapi import APIRouter, HTTPException

router = APIRouter()

DATA_DIR = Path(__file__).parent.parent.parent / "data" / "problems"


@router.get("/problems")
async def list_problems():
    problems = []
    for f in sorted(DATA_DIR.glob("*.json")):
        try:
            with open(f, encoding="utf-8") as fp:
                data = json.load(fp)
            problems.append({
                "id": data["id"],
                "title": data["title"],
                "tags": data.get("tags", []),
                "prompt": data.get("prompt", ""),
                "file": f.name,
            })
        except Exception:
            continue
    return problems


@router.get("/problems/{file_name}")
async def get_problem(file_name: str):
    if not file_name.endswith(".json") or "/" in file_name or ".." in file_name:
        raise HTTPException(status_code=400, detail="Invalid file name")
    path = DATA_DIR / file_name
    if not path.exists():
        raise HTTPException(status_code=404, detail="Problem not found")
    with open(path, encoding="utf-8") as fp:
        return json.load(fp)
