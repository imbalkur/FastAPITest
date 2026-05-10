from fastapi import FastAPI
from app.routes.issues import router as issues_router
from app.middleware.timer import timer_middleware
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.include_router(issues_router)
app.middleware("http")(timer_middleware)
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

@app.get('/health')

def healthCheck():
    return {"status": "ok"}

items = [
    {"id": 1, "color": "Red"},
    {"id": 2, "color": "Blue"},
    {"id": 3, "color": "Yellow"},
]

@app.get('/items')
def get_items():
    return items

@app.get("/items/{item_id}")
def read_item(item_id: int):
    # return {"item_id": item_id}
    for item in items:
        if item["id"] == item_id:
            return item
    return {"error": "Item not found"}

@app.post('/create')
def create_items(item: dict):
    items.append(item)
    return item