# roboblog-examples

A simple FastAPI application that greets users.

## Installation

```bash
pip install -r requirements.txt
```

## Running the Application

```bash
uvicorn main:app --reload
```

The application will be available at `http://localhost:8000`

## API Endpoints

- `GET /` - Root endpoint with a welcome message
- `GET /greet` - Default greeting endpoint
- `GET /greet/{name}` - Personalized greeting for a specific user
- `GET /date` - Returns the current date and time
- `GET /time` - Returns the current time in various formats

## API Documentation

Once running, you can access:
- Interactive API docs (Swagger UI): `http://localhost:8000/docs`
- Alternative API docs (ReDoc): `http://localhost:8000/redoc`