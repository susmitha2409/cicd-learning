from fastapi import FastAPI

app = FastAPI(title="CI/CD Learning Application")


@app.get("/")
def home():
    return {
        "message": "Welcome to CI/CD Learning"
    }


@app.get("/add/{a}/{b}")
def add_numbers(a: int, b: int):
    return {
        "result": a + b
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }
    
@app.get("/Sushmi")
def strong():
    return {"message":"beauty"}
