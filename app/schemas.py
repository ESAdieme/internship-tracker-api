from pydantic import BaseModel, ConfigDict
from enum import Enum

class ApplicationStatus(str, Enum):
    TO_APPLY = "To Apply"
    APPLIED = "Applied"
    SCREENING = "Screening"
    INTERVIEW = "Interview"
    PROCESSING = "Processing"
    ACCEPTED = "Accepted"
    DECLINED = "Declined"

class ApplicationStart(BaseModel):

    company_name: str
    job_name: str
    job_description: str | None = None
    job_requirement: str | None = None
    stage_tracker: ApplicationStatus = ApplicationStatus.TO_APPLY # Stages -> To Apply, Applied, Screening, Interview, Processing, Accepted/Declined

class ApplicationSend(ApplicationStart): # Sends Information back
    id: int

    model_config = ConfigDict(from_attributes=True) # Allows Pydantic to read data from sqlalchemy

class ApplicationUpdate(BaseModel):

    company_name: str | None = None
    job_name: str | None = None
    job_description: str | None = None
    job_requirement: str | None = None
    stage_tracker: ApplicationStatus | None = None