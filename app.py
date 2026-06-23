from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)

# Путь к файлу с данными
DATA_FILE = 'courses.json'

# Функция для загрузки данных из JSON
def load_courses():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

# Функция для сохранения данных в JSON
def save_courses(courses):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(courses, f, ensure_ascii=False, indent=2)

# Главная страница - список курсов
@app.route('/')
def index():
    courses = load_courses()
    return render_template('index.html', courses=courses)

# Страница добавления курса
@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        # Получаем данные из формы
        name = request.form.get('name')
        platform = request.form.get('platform')
        duration = request.form.get('duration')
        difficulty = request.form.get('difficulty')
        
        # Проверяем, что все поля заполнены
        if name and platform and duration and difficulty:
            try:
                duration = int(duration)
                difficulty = int(difficulty)
                if 1 <= difficulty <= 5:
                    # Создаем новый курс
                    new_course = {
                        'name': name,
                        'platform': platform,
                        'duration': duration,
                        'difficulty': difficulty
                    }
                    # Загружаем существующие курсы и добавляем новый
                    courses = load_courses()
                    courses.append(new_course)
                    save_courses(courses)
                    return redirect(url_for('index'))
            except ValueError:
                pass  # В случае ошибки просто обновим страницу
        
        return redirect(url_for('add'))
    
    return render_template('add.html')

# Удаление курса по индексу
@app.route('/delete/<int:index>')
def delete(index):
    courses = load_courses()
    if 0 <= index < len(courses):
        courses.pop(index)
        save_courses(courses)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
