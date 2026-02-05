from fastapi import FastAPI

app = FastAPI()

@app.get("/users/{user_id}/items/{item_id}")
async def read_user_item(user_id: int, item_id: str, q: str | None = None, short: bool = False):
    item = {"user_id": user_id, "item_id": item_id}

    if q:
        item.update({"q": q})
    if not short:
        item.update({
            "desc": "this is an amazing item"
        })
    return item