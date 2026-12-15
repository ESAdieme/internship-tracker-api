import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app, get_db
from app.database import base

# Test Database Preparation
database = "sqlite:///test.db"
engine = create_engine(database, connect_args={"check_same_thread": False}, poolclass=StaticPool)
testSession = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Override "App" folder get_db dependency
def override_get_db():
    db = testSession()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)

# Creates new tables before new test and drops them after
@pytest.fixture(autouse=True)
def set_database():
    base.metadata.create_all(engine)
    yield
    base.metadata.drop_all(engine)

# Test function for creating a new application
def test_application_start():
    response = client.post("/applications", json={"company_name": "Microsoft", "job_name": "Software Engineer Intern"})
    assert response.status_code == 200 # Status Code: OK
    data = response.json()
    assert data["company_name"] == "Microsoft"
    assert data["job_name"] == "Software Engineer Intern"
    assert "id" in data

# Test function for application error
def test_application_reject():
    response = client.post("/applications", json={"company_name": "Amazon AWS", "job_name": "Mobile Developer", "stage_tracker": "InvalidStage"})
    assert response.status_code == 422

# Test function for application filter
def test_application_filter():
    response = client.post("/applications", json={"company_name": "Google", "job_name": "Software Engineer", "stage_tracker": "Interview"})
    assert response.status_code == 200
    response = client.post("/applications", json={"company_name": "Halifax", "job_name": "Front-End Developer", "stage_tracker": "Applied"})
    assert response.status_code == 200
    response = client.get("/applications?stage_tracker=Interview")
    assert response.status_code == 200
    assert len(response.json()) == 1

# Test function for application updating
def test_application_update():
    response = client.post("/applications", json={"company_name": "NatWest", "job_name": "Software Developer", "stage_tracker": "Applied"})
    assert response.status_code == 200
    app_id = response.json()["id"]
    response = client.patch(f"/applications/{app_id}", json={"stage_tracker": "Interview"})
    assert response.status_code == 200

# Test function for application deletion
def test_application_delete():
    response = client.post("/applications", json={"company_name": "Asda", "job_name": "Software Developer", "stage_tracker": "Applied"})
    assert response.status_code == 200
    app_id = response.json()["id"]
    response = client.delete(f"/applications/{app_id}")
    assert response.status_code == 204 # No Content Found
    response = client.get(f"/applications/{app_id}")
    assert response.status_code == 404 # Not Found

# Run Command: pytest -v