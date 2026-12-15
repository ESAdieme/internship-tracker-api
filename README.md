# Job & Internship Application Tracker API

This project tracks a student's application process through a RESTful API.  

It allows the user to add an application with the company's name, job title, job description, job requirement and the stage the job is (Through: To Apply, Applied, Interview, Screening, Processing, Accepted/Declined)

This program tackles management and organisation, which has an interactive API documentation using SwaggerUI and the values can be modified. The software implements query filtering for searching values and strict stage validation to reduce chances of errors when writing the current stage of the application.

## Tech Stack

The tools used include:

- Python
- FastAPI
- SQLAlchemy
- Pydantic
- SQLite
- Pytest

## Project Structure

The project is separated through two folder structures: "app" and "test". "App" folder handles the main code functionality, "test" holds endpoint testing how the program works together and the CRUD functionality.

The file structure works as below:

```text
app/__init__.py
app/database.py
app/main.py
app/models.py
app/schemas.py

test/__init__.py
test/test_api.py

requirements.txt
README.md
```

## Getting Started

1. Clone the repository and navigate it to your project directory 
```bash
git clone https://github.com/ESAdieme/internship-tracker-api.git

cd internship-tracker-api
```
2. Create and activate a virtual environment 
```bash 
python -m venv .venv
```
and the Windows activation command
```bash 
.venv\Scripts\activate
```
you can source
```bash
source .venv/bin/activate
```
for macOS/Linux.

3. Install the dependencies

```bash
pip install -r requirements.txt
```

4. Start the development server

```bash
uvicorn app.main:app --reload
```

With the server URL

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

- POST /applications: Allows the user to create a new application
- GET /applications: search and receive a desired application by searching for the company name or the current stage the application is at
- GET /applications/{application_id}: search and receive application by the application ID
- PATCH /applications/{application_id}: Slightly updates an application, can be found by searching for application's id
- DELETE /applications/{application_id}: Deletes an application by ID

## Running Tests

To run separated tests from the root directory use

```bash
pytest -v
```

Running tests here are completely separate from the main database so nothing effects the main database.