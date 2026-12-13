from sqlalchemy import Column, Integer, String
from .database import base

class Application(base):
    __tablename__ = "applications" # Table Name

    id = Column(Integer, primary_key=True, index=True)
    company_name = Column(String, nullable=False)
    job_name = Column(String, nullable=False)
    job_description = Column(String, nullable=True) # Company not have a description / Mainly optimised for quickly logging companies
    job_requirement = Column(String, nullable=True) # Company may not have a job requirement
    stage_tracker = Column(String, default="To Apply" ,nullable=False) # Stages -> To Apply, Applied, Screening, Interview, Processing, Accepted/Declined