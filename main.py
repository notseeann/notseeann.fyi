from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "It's Sean. Not See-Ann."}
