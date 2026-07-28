import sqlite3
from flask import Flask, render_template, redirect, url_for, request

app = Flask(__name__)

def connect_to_db():
    connect = sqlite3.connect('police.db')
    connect.row_factory = sqlite3.Row
    return connect

def create_table():
    connect = connect_to_db()
    connect.execute('''
        CREATE TABLE IF NOT EXISTS police(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT NOT NULL,
        fio TEXT NOT NULL,
        summa INTEGER
        )
    ''')

@app.route("/")
def home():
    connect = connect_to_db()
    fines  = connect.execute('SELECT * FROM police').fetchall()
    connect.close()
    return render_template("index.html", fines=fines)

@app.route("/new_fine", methods=['POST'])
def add():
    date = request.form.get('date')
    fio = request.form.get('fio')
    summa = request.form.get('summa')
    connect = connect_to_db()
    connect.execute('INSERT INTO police (date, fio, summa) VALUES (?, ?, ?)', (date, fio, summa,))
    connect.commit()
    connect.close()
    return redirect(url_for('home'))

@app.route("/delete/<int:id>")
def delete(id):
    connect = connect_to_db()
    connect.execute('DELETE FROM police WHERE id = ?', (id,))
    connect.commit()
    connect.close()
    return redirect(url_for('home'))

create_table()
app.run(debug=True)