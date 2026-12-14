from fastapi import FastAPI, Request, Form, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, Field

app = FastAPI(title="Калькулятор автосервиса")
templates = Jinja2Templates(directory="templates")

CATALOG = {
    "oil_change": {"name": "Замена моторного масла", "price": 1500},
    "brake_pads": {"name": "Замена тормозных колодок", "price": 2200},
    "wheel_balance": {"name": "Балансировка колеса", "price": 450},
    "diagnostics": {"name": "Компьютерная диагностика", "price": 1200},
}

class CalcRequest(BaseModel):
    code: str
    quantity: int = Field(..., ge=1)

@app.post("/api/calculate")
def api_calculate(data: CalcRequest):
    item = CATALOG.get(data.code)
    if not item:
        raise HTTPException(status_code=404, detail="Услуга не найдена")
    return {
        "item": item["name"],
        "quantity": data.quantity,
        "total": item["price"] * data.quantity
    }

@app.get("/", response_class=HTMLResponse)
def get_form(request: Request):
    return templates.TemplateResponse("index.html", {
        "request": request,
        "catalog": CATALOG,
        "result": None,
        "error": None
    })

@app.post("/", response_class=HTMLResponse)
def post_form(request: Request, code: str = Form(...), quantity: int = Form(...)):
    item = CATALOG.get(code)
    error = None
    result = None

    if not item:
        error = "Выбрана несуществующая услуга."
    elif quantity < 1:
        error = "Количество должно быть не меньше 1."
    else:
        result = {
            "name": item["name"],
            "quantity": quantity,
            "total": item["price"] * quantity
        }

    return templates.TemplateResponse("index.html", {
        "request": request,
        "catalog": CATALOG,
        "result": result,
        "error": error
    })
  
