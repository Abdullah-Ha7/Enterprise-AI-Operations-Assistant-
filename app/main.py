from fastapi import FastAPI

app = FastAPI(
    title="Enterprise AI Operations Assistant",
    description="An AI-powered business operations assistant",
    version="1.0.0"
)

@app.get("/")
def home():
    return {"message": "Enterprise AI Operations Assistant is running!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
