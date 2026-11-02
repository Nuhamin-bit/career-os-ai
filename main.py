from typing import List, Optional

from dotenv import load_dotenv
from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

load_dotenv()

from backend import ai  # noqa: E402
from backend.database import Base, engine, get_db  # noqa: E402
from backend.models import Application  # noqa: E402

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Career OS AI",
    description="Score how well a resume matches a job, get ATS suggestions, and track applications.",
    version="1.1.0",
)


class JobRequest(BaseModel):
    job_description: str
    resume: str


class ApplicationIn(BaseModel):
    company: str
    role: str
    job_description: str
    resume: str
    status: str = "Applied"
    analyze: bool = False


class ApplicationOut(BaseModel):
    id: int
    company: str
    role: str
    status: str
    analysis: Optional[str] = None

    class Config:
        from_attributes = True


class StatusUpdate(BaseModel):
    status: str


def run_ai(fn, *args):
    try:
        return fn(*args)
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"AI request failed: {e}")


@app.get("/")
def home():
    return {"message": "Career OS AI is running. Open /docs to try it."}


@app.post("/analyze-job")
def analyze_job(data: JobRequest):
    return {"analysis": run_ai(ai.analyze_job, data.job_description, data.resume)}


@app.post("/optimize-resume")
def optimize_resume(data: JobRequest):
    return {"suggestions": run_ai(ai.optimize_resume, data.job_description, data.resume)}


@app.post("/applications", response_model=ApplicationOut)
def add_application(data: ApplicationIn, db: Session = Depends(get_db)):
    analysis = run_ai(ai.analyze_job, data.job_description, data.resume) if data.analyze else None
    row = Application(company=data.company, role=data.role, status=data.status,
                      job_description=data.job_description, resume_text=data.resume, analysis=analysis)
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


@app.get("/applications", response_model=List[ApplicationOut])
def list_applications(db: Session = Depends(get_db)):
    return db.query(Application).order_by(Application.id.desc()).all()


@app.patch("/applications/{app_id}", response_model=ApplicationOut)
def update_status(app_id: int, data: StatusUpdate, db: Session = Depends(get_db)):
    row = db.get(Application, app_id)
    if not row:
        raise HTTPException(status_code=404, detail="Application not found")
    row.status = data.status
    db.commit()
    db.refresh(row)
    return row
