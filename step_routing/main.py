from fastapi import FastAPI, Query
from typing import List, Dict

app = FastAPI()

# 두가지 매개변수를 명확하게 구분하여 사용함으로써
# API의 정확성과 편의성을 향상시킬 수 있습니다.
# 개발자는 복잡한 요청도 명료하게 구분하여 처리하는 API설계를 할 수 있습니다.

# 기본 endpoint
@app.get('/')
async def read_root():
    return {"message":"Hello, FastAPI"}

# 경로 파라메터 방식
@app.get("/items/{item_id}")
async def read_item(item_id):
    return{"item_id": item_id}

# 복수 경로 파라메터 방식
@app.get("/users/{user_id}/items/{item_name}")
async def read_item(user_id ,item_name):
    return{"user_id":user_id, "item_name":item_name}

# 쿼리 파라메터 방식
@app.get("/items/")
def read_items(skip = 0, limit = 10):
    return{"skip":skip, "limit":limit}

# 리스트
@app.get("/items/")
def read_items(q:List[int] = Query([])):
    return{"q":q}

@app.post("/create_items/")
def create_item(item : Dict[str, int]):
    return item

@app.post("/items/")
def create_item(item: dict):
    return {"item": item}

@app.put("/item/{item_id}")
def update_item(item_id:int, item:dict):
    return{"item_id":item_id, "update_item":item}

@app.delete("/items/{item_id}")
def delete_item(item_id:int):
    return{"message":f"Item {item_id} has been deleted"}