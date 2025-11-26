from flask import Flask, render_template, request, redirect, url_for
import json
import random
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'

def load_crew():
    try:
        with open('members/crew.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"Ошибка загрузки crew.json: {e}")
        return []

@app.route('/')
@app.route('/index')
def index():
    links = [
        {'url': '/list_prof/ol', 'name': 'Список профессий (нумерованный)'},
        {'url': '/list_prof/ul', 'name': 'Список профессий (маркированный)'},
        {'url': '/distribution', 'name': 'Размещение по каютам'},
        {'url': '/member/1', 'name': 'Член экипажа №1'},
        {'url': '/member/random', 'name': 'Случайный член экипажа'},
        {'url': '/room/male/25', 'name': 'Оформление каюты (мужчина 25 лет)'},
        {'url': '/room/female/18', 'name': 'Оформление каюты (девушка 18 лет)'},
        {'url': '/astronaut_selection', 'name': 'Запись добровольцем'},
        {'url': '/galery', 'name': 'Галерея'}
    ]
    return render_template('index.html', title='Добро пожаловать!', links=links)

@app.route('/list_prof/<list_type>')
def list_prof(list_type):
    professions = [
        "Инженер",
        "Пилот",
        "Строитель",
        "Врач",
        "Климатолог",
        "Метеоролог",
        "Оператор марсохода",
        "Штурман",
        "Пилот дронов"
    ]
    return render_template('list_prof.html', title='Список профессий',
                         professions=professions, list_type=list_type)

@app.route('/distribution')
def distribution():
    crew = load_crew()
    return render_template('distribution.html', title='Размещение', crew=crew)

@app.route('/member/<int:number>')
def member_by_number(number):
    crew = load_crew()
    if number < 1 or number > len(crew):
        return render_template('error.html',
                             title='Ошибка',
                             message=f'Член экипажа с номером {number} не найден. Всего членов экипажа: {len(crew)}'), 404
    member_data = crew[number - 1]
    return render_template('member.html', title='Член экипажа', member=member_data)

@app.route('/member/random')
def member_random():
    crew = load_crew()
    if not crew:
        return "Данные экипажа не загружены", 404
    member_data = random.choice(crew)
    return render_template('member.html', title='Член экипажа', member=member_data)

@app.route('/room/<sex>/<int:age>')
def room(sex, age):
    return render_template('room.html', title='Оформление каюты', sex=sex, age=age)

@app.route('/astronaut_selection')
def astronaut_selection():
    return render_template('astronaut_selection.html', title='Запись добровольцем')

@app.route('/galery')
def galery():
    return render_template('galery.html', title='Галерея')

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8080, debug=True)