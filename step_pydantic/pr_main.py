from pathlib import Path
from fastapi import FastAPI, HTTPException, Request
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from typing import Optional

app = FastAPI()
templates = Jinja2Templates(directory=Path(__file__).parent / "templates")
memos = []

# 과제 1. 메모 등록 API 만들기
class Memo(BaseModel):
    title: str
    content: str
    is_important: bool = None        
@app.post("/memo/")
async def cr_memo(memo:Memo):
    memo_id = len(memos) +1
    saved_memo = {
        "memo_id": memo_id,
        "title": memo.title,
        "content": memo.content,
        "is_important": memo.is_important,
    }
    memos.append(saved_memo)
    return {"memo": memo}

# 과제 2. 회원가입 API — 비밀번호는 돌려주지 않기
class UserSignup(BaseModel):
    username:str
    email:str
    password:str
    age:int
    marketing_agree:bool = False
@app.post("/users/signup")
async def usersignup(user:UserSignup):
    return{
        "message": f"{user.username}님, 가입을 환영합니다!",
        "user": {
            "username": user.username,
            "email": user.email,
            "age": user.age,
            "marketing_agree": user.marketing_agree
        }}

# 과제 3. 쇼핑몰 주문 금액 계산 API
class Order(BaseModel):
    product_name:str
    price:float
    quantity:int
    coupon_code:str | None = None
@app.post("/orders/")
async def create_orders(order:Order):
    total_price = order.price * order.quantity
    if order.coupon_code == "WELCOME10":
        discount = total_price * 0.1
    else:
        discount = 0
    final_price = total_price - discount
    return{
        "product_name":order.product_name,
        "quantity":order.quantity,
        "total_price":total_price,
        "discount":discount,
        "final_price":final_price,
    }

# 과제 4. 메모 수정 API (경로 매개변수 + 요청 바디)
class MemoUpdate(BaseModel):
    title: str
    content: str
    is_important: bool = None  
@app.put("/memos/{memo_id}")
async def update_memo(memo_id: int, memo: MemoUpdate):
    for saved_memo in memos:
        if saved_memo["memo_id"] == memo_id:
            saved_memo.update(memo.model_dump())
            return {"memo_id": memo_id, "updated_memo": saved_memo}

    raise HTTPException(
        status_code=404,
        detail=f"Memo {memo_id} not found",
    )
# 과제 5. 할 일(To-Do) 관리 API — 등록 · 목록 · 상세 조회
todo_db = []
class Todo(BaseModel):
    task: str
    priority: int = 3
    done:bool = False
@app.get("/todos/page")
async def todos_page(request: Request):
    return templates.TemplateResponse(request, "todos.html", {"todos": todo_db})

@app.post("/todos/")
async def add_todo(todo:Todo):
    todo_id = len(todo_db)
    todo_db.append(todo)
    print(f"현재 todo_db: {todo_db}")
    return{"todo_id":todo_id, "todo":todo}
@app.get("/todos/")
async def get_todo(skip : int = 0, limit : int = 10):
    return{
        "total":len(todo_db),
        "todos":todo_db[skip : skip + limit]
    }

def check_todo_id(todo_id: int):
    if todo_id < 0 or todo_id >= len(todo_db):
        raise HTTPException(
            status_code=404,
            detail=f"{todo_id}번 할 일이 없습니다.",
        )
@app.get("/todos/{todo_id}")
async def getid_todo(todo_id:int):
    try:
        check_todo_id(todo_id)
    except HTTPException as error:
        raise  error
    else:
        return{"todo_id":todo_id, "todo":todo_db[todo_id]}
@app.put("/todos/{todo_id}")
async def update_todo(todo_id:int, todo:Todo):
    try:
        check_todo_id(todo_id)
    except HTTPException as error:
        raise  error
    else:
        todo_db[todo_id] = todo
        return{"todo_id":todo_id, "todo":todo_db[todo_id]}
@app.delete("/todos/{todo_id}")
async def delete_todo(todo_id: int):
    try:
        check_todo_id(todo_id)
    except HTTPException as error:
        raise error
    else:
        deleted_todo = todo_db.pop(todo_id)
        return {"todo_id": todo_id, "deleted_todo": deleted_todo}
