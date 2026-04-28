from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def reaad_root():
    return {"message": "Hola Mundo. te saludo desde FastAPI"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "q": q}
