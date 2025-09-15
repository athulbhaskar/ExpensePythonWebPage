from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

DB_NAME='expense.db'


def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS expense 
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  description TEXT,
                  amount REAL,
                  category TEXT,
                  date TEXT)''')
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def index():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT * FROM expense")
    expenses = c.fetchall()
    conn.close()
    if expenses:
        return render_template('view.html', expenses=expenses)
    else:
        return render_template('index.html')
    
@app.route('/add')
def add():
      return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    discription = request.form['description']
    amount = float(request.form['amount'])
    category = request.form['category']      
    date=request.form['date']   
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("INSERT INTO expense (description, amount, category,date) VALUES (?, ?, ?,?)", (discription, amount, category,date))
    conn.commit()
    conn.close()

    return redirect(url_for('index'))

@app.route('/getDetails')
def getDetails():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT * FROM expense")
    expenses = c.fetchall()
    conn.close()
    return render_template('view.html', expenses=expenses)
      

@app.route('/edit/<int:id>')
def edit(id):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT * FROM expense WHERE id=?", (id,))
    expense = c.fetchone()
    conn.close()
    return render_template('update.html', expense=expense)

@app.route('/delete/<int:id>')
def delete(id):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("DELETE FROM expense WHERE id=?", (id, ))
    conn.commit()
    c.execute("SELECT * FROM expense")
    expenses = c.fetchall()
    conn.close()
    return render_template('view.html', expenses=expenses)

@app.route('/update/<int:id>', methods=['POST'])
def update(id):
    discription = request.form['description']
    amount = float(request.form['amount'])
    category = request.form['category']
    date=request.form['date']
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("UPDATE expense SET description=?, amount=?, category=?, date=? WHERE id=?", (discription, amount, category, date, id))
    conn.commit()
    c.execute("SELECT * FROM expense")
    expenses = c.fetchall()
    conn.close()
    return render_template('view.html', expenses=expenses)


if __name__ == '__main__':
    app.run(debug=True)
