from fastapi import FastAPI, Depends, HTTPException, status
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

@app.get("/applications", response_model=list[schemas.ApplicationSend])
def get_applications(stage_tracker: schemas.ApplicationStatus | None = None, company_name: str | None = None, db: Session = Depends(get_db)):
    query = db.query(models.Application)

    if stage_tracker:
        query = query.filter(models.Application.stage_tracker == stage_tracker) # Searches Queries for exact name in the database

    if company_name:
        query = query.filter(models.Application.company_name.ilike(f'%{company_name}%')) # Searches Queries with Case-insensitive partial text match

    return query.all() #Returns the values found


@app.get("/applications/{application_id}", response_model=schemas.ApplicationSend)
def get_application_id(application_id: int, db: Session = Depends(get_db)):

    db_application = db.query(models.Application).filter(models.Application.id == application_id).first()
    if not db_application:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Application not found")
    return db_application

@app.patch("/applications/{application_id}", response_model=schemas.ApplicationSend)
def patch_application_id(application_id: int, application: schemas.ApplicationUpdate, db: Session = Depends(get_db)):

    db_application = db.query(models.Application).filter(models.Application.id == application_id).first()
    if not db_application:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Application not found")
    update_application = application.model_dump(exclude_unset=True)
    for key, value in update_application.items():
        setattr(db_application, key, value)
    db.commit()
    db.refresh(db_application)
    return db_application

@app.delete("/applications/{application_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_application_id(application_id: int, db: Session = Depends(get_db)):

    db_application = db.query(models.Application).filter(models.Application.id == application_id).first()
    if not db_application:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Application not found")
    db.delete(db_application)
    db.commit()