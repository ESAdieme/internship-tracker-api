from docutils.nodes import status
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from . import models, schemas
from .database import engine, sessionLocal

# Creates database file if it doesn't exist
models.base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/applications", response_model=schemas.ApplicationSend)

def create_application(application: schemas.ApplicationStart, db: Session = Depends(get_db)):

    # Dumps pydantic data into the sqlalchemy model
    db_application = models.Application(**application.model_dump())
    db.add(db_application)
    db.commit()
    db.refresh(db_application) # Refreshes so object has new database id
    return db_application