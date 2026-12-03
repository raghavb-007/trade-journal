from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Trade journal is running"}