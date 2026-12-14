
from fastapi import FastAPI

app = FastAPI(
    title="Outdoor Temperature API",
    description="API for receiving and retrieving outdoor temperature measurements."
)


@app.get("/")
def root():
    return {"message": "Outdoor Temperature API is running"}
