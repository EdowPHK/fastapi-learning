from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def root_get():
    return {"message": "Hello World (GET)"}

@app.post("/")
async def root():
    return {"message": "Hello World (POST)"}