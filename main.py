from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello World", "status": "live"}

@app.get("/health")
def health():
    return {"status": "ok"}