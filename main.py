from fastapi import FastAPI
from datetime import datetime

app = FastAPI()


@app.get("/")
def read_root():
    """Root endpoint that greets the user."""
    return {"message": "Hello! Welcome to the greeting API!"}


@app.get("/greet/{name}")
def greet_user(name: str):
    """Greet a specific user by name."""
    return {"message": f"Hello, {name}! Nice to meet you!"}


@app.get("/greet")
def greet_default():
    """Default greeting endpoint."""
    return {"message": "Hello, User! How can I help you today?"}


@app.get("/date")
def get_current_date():
    """Return the current date and time."""
    current_datetime = datetime.now()
    return {
        "date": current_datetime.strftime("%Y-%m-%d"),
        "time": current_datetime.strftime("%H:%M:%S"),
        "datetime": current_datetime.isoformat(),
        "timestamp": current_datetime.timestamp()
    }


@app.get("/time")
def get_current_time():
    """Return the current time."""
    current_datetime = datetime.now()
    return {
        "time": current_datetime.strftime("%H:%M:%S"),
        "time_12h": current_datetime.strftime("%I:%M:%S %p"),
        "hour": current_datetime.hour,
        "minute": current_datetime.minute,
        "second": current_datetime.second
    }
