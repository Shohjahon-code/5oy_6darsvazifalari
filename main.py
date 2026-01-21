from fastapi import FastAPI, Path, Body
from typing import Annotated 
import uvicorn


app = FastAPI()


@app.get("/")
def start() ->dict:
    return {
        "message": "boshlandi"
    }





users = [
    {"id": 1, "name": "Shohjahon", "address": "Fergana"},
    {"id": 2, "name": "Shohruh", "address": "Rishton"},
    {"id": 3, "name": "Shohruz", "address": "Andijon"},
    {"id": 4, "name": "Umid", "address": "Namangan"},
    {"id": 5, "name": "Mashhura", "address": "Quva"},
]


@app.get("/users/")
def userlar() -> list[dict]:
    return users


@app.get("/users/{id}")
def topish(id: Annotated[int, Path(ge=1, le=5)]) -> dict:
    for a in users:
        if a.get("id") == id:
            return a
        

@app.get("/users/{ad}") 
def manzil(ad: str) -> dict:
    for a in users:
        if a.get("address") == ad:
            return a
    return {"message": "bunday adres yoq!"}


@app.post("/users/")
def qoshish(name:str = Body(), address:str= Body()):
    users.append(
        {
            "id": len(users)+1,
            "name": name,
            "address": address
        }
    )




if __name__=="__main__":
    uvicorn.run(app, port=8001)