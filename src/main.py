from fastapi import FastAPI
import uvicorn
app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Welcome to Bihar",
     "status":"healthy"}


if __name__ == "__main__":
        uvicorn.run("main:app",hoşt="127.0.0.1", port=8000 ,
         reload=true)