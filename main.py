from fastapi import FastAPI

app = FastAPI()


@app.get("/api/ok", status_code=200)
async def estado():
    return {"estado: ok"}
