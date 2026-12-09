# Rangmanch – Theatre Reviews API

A RESTful API built using **FastAPI and SQLite** for managing theatre reviews. The application allows users to create, retrieve, update, and delete reviews, calculate average ratings for plays, and retrieve reviews with pagination support.

## Problem Statement

Rangmanch, a Pune-based theatre booking startup, needs a review management API that allows audiences to rate and review theatre plays. The API powers the application's review section and displays average ratings for plays.

## Key Features

- **Create Reviews:** Add new theatre reviews.
- **Read Reviews:** Retrieve reviews with pagination support.
- **Update Reviews:** Modify existing reviews.
- **Delete Reviews:** Remove reviews.
- **Average Ratings:** Calculate average ratings per play.
- **Database Integration:** Store review information using SQLite.
- **Session Management:** Manage database sessions through FastAPI dependency injection.

## Technology Stack

- Python
- FastAPI
- SQLite
- SQLModel
- SQLAlchemy
- Pydantic
- Uvicorn

## Project Structure

```text
Rangmanch/
│
├── routes/
│   ├── __init__.py
│   └── reviews.py
│
├── database.py
├── main.py
├── models.py
├── requirements.txt
├── .gitignore
└── README.md
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/reviews` | Create a review |
| GET | `/reviews` | Retrieve paginated reviews |
| PATCH | `/reviews/{id}` | Update a review |
| DELETE | `/reviews/{id}` | Delete a review |

The API also supports average-rating calculations per play.

## Architecture

1. The theatre application sends requests to the FastAPI server.
2. FastAPI processes the incoming requests.
3. SQLModel handles database models and interactions.
4. Database sessions are provided using dependency injection.
5. SQLite stores the review records.
6. The API returns the requested review information or operation result.

## Installation and Execution

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
cd Rangmanch
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
uvicorn main:app --reload
```

### 6. Access API documentation

Open the following URL in your browser:

```text
http://127.0.0.1:8000/docs
```

## Key Concepts Implemented

- RESTful API development
- CRUD operations
- SQLModel database models
- SQLite database integration
- Database session management
- FastAPI dependency injection
- Pagination
- Aggregate queries for average ratings
- Modular API routing

## Future Enhancements

- User authentication and authorization
- Review validation and moderation
- Search and filtering
- Automated API testing
- Deployment to a cloud platform

## Author

**Aman Abhishek**

