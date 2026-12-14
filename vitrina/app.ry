from flask import Flask, render_template, abort

app = Flask(__name__)

CATALOG = {
    "oil_change": {
        "name": "Замена моторного масла",
        "price": 1500,
        "description": "Полная замена масла в двигателе, установка нового масляного фильтра и проверка уровня жидкостей."
    },
    "brake_pads": {
        "name": "Замена тормозных колодок",
        "price": 2200,
        "description": "Демонтаж старых колодок, чистка направляющих суппортов и установка нового комплекта на одну ось."
    },
    "wheel_balance": {
        "name": "Балансировка колеса",
        "price": 450,
        "description": "Мойка колеса, проверка геометрии диска и точная балансировка на стенде (цена за 1 колесо)."
    },
    "diagnostics": {
        "name": "Компьютерная диагностика",
        "price": 1200,
        "description": "Считывание и расшифровка кодов ошибок двигателя, АКПП и электронных систем автомобиля."
    }
}

@app.route("/")
def index():
    return render_template("index.html", catalog=CATALOG)

@app.route("/item/<code>")
def item_detail(code):
    item = CATALOG.get(code)
    if not item:
        abort(404)
    return render_template("item.html", code=code, item=item)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
