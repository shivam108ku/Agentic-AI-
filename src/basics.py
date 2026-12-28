from fastapi import FastAPI
from fastapi import Request
import uvicorn

app = FastAPI(
    title="Shivam",
    description="Learning",
    version="1.2.1",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",

)

@app.get("/")
def read_root():
    """Root End point - Health Check"""
    # Fastapi Converts this dict into json
    return{"message":"Welcome", "status":"Healthy"}



@app.get("/about")
def about_root():
    return {
        "message":"Welcome to about", "status":"healthy"
    }

