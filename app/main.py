from pathlib import Path
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from app.database import engine
from app import models
from app.routers import problems, votes

# Create DB tables on startup
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="PM Multiverse")

BASE_DIR = Path(__file__).parent.parent
STATIC_DIR = BASE_DIR / "static"
DATA_DIR = BASE_DIR / "data"

# Mount static assets and data files
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")
app.mount("/data", StaticFiles(directory=str(DATA_DIR)), name="data")

# API routers
app.include_router(problems.router, prefix="/api")
app.include_router(votes.router, prefix="/api")


@app.get("/")
async def index():
    return FileResponse(str(STATIC_DIR / "index.html"))


@app.get("/problem")
async def problem_page():
    return FileResponse(str(STATIC_DIR / "problem.html"))
