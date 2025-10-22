from fastapi import FastAPI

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
