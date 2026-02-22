from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from pydantic import BaseModel
from app.database import get_db
from app.models import Vote

router = APIRouter()

VALID_PERSONAS = {"cagan", "torres", "doshi", "lenny", "exec"}


class VoteCreate(BaseModel):
    problem_id: str
    persona: str


def _get_counts(db: Session, problem_id: str) -> dict:
    rows = (
        db.query(Vote.persona, func.count(Vote.id))
        .filter(Vote.problem_id == problem_id)
        .group_by(Vote.persona)
        .all()
    )
    return {persona: count for persona, count in rows}


@router.get("/votes/{problem_id}")
async def get_votes(problem_id: str, db: Session = Depends(get_db)):
    return _get_counts(db, problem_id)


@router.post("/votes")
async def cast_vote(vote: VoteCreate, db: Session = Depends(get_db)):
    if vote.persona not in VALID_PERSONAS:
        raise HTTPException(status_code=400, detail="Invalid persona")
    if not vote.problem_id:
        raise HTTPException(status_code=400, detail="problem_id required")

    db_vote = Vote(problem_id=vote.problem_id, persona=vote.persona)
    db.add(db_vote)
    db.commit()

    return _get_counts(db, vote.problem_id)
