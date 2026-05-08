from flask import Flask, render_template, request, redirect, url_for, flash
import os

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/catalog')
def catalog():
    # Sample furniture data
    furniture_items = [
        {"id": 1, "name": "Кухня 'Скандинавия'", "category": "kitchen", "image": "static/images/kitchen1.jpg", "description": "Изысканный дизайн кухни в скандинавском стиле"},
        {"id": 2, "name": "Кухня 'Лагуна'", "category": "kitchen", "image": "static/images/kitchen2.jpg", "description": "Уютная кухня с современным подходом"},
        {"id": 3, "name": "Кухня 'Модерн'", "category": "kitchen", "image": "static/images/kitchen3.jpg", "description": "Современная кухня с яркими акцентами"},
        {"id": 4, "name": "Прихожая 'Веста'", "category": "hallway", "image": "static/images/hallway1.jpg", "description": "Функциональная прихожая для большой семьи"},
        {"id": 5, "name": "Прихожая 'Элегант'", "category": "hallway", "image": "static/images/hallway2.jpg", "description": "Элегантное решение для узкой прихожей"},
        {"id": 6, "name": "Прихожая 'Оптима'", "category": "hallway", "image": "static/images/hallway3.jpg", "description": "Компактная прихожая для маленькой квартиры"},
        {"id": 7, "name": "Гостиная 'Комфорт'", "category": "living-bedroom", "image": "static/images/living1.jpg", "description": "Уютная гостиная для всей семьи"},
        {"id": 8, "name": "Спальня 'Релакс'", "category": "living-bedroom", "image": "static/images/bedroom1.jpg", "description": "Стильная спальня с местом для хранения"},
        {"id": 9, "name": "Гостиная 'Премиум'", "category": "living-bedroom", "image": "static/images/living2.jpg", "description": "Роскошная гостиная в классическом стиле"}
    ]
    return render_template('catalog.html', items=furniture_items)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']
        message = request.form['message']
        
        # Here we would normally send the data somewhere (email, DB, etc.)
        # For now, just show success message
        flash('Спасибо за ваш запрос! Мы свяжемся с вами в ближайшее время.', 'success')
        return redirect(url_for('contact'))
    
    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True)