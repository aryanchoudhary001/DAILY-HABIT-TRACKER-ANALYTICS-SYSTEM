from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Home page: show all habits
@app.route('/')
def index():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM habits")
    habits = cursor.fetchall()
    conn.close()
    return render_template('index.html', habits=habits)

# Add Habit page (form)
@app.route('/add_page')
def add_page():
    return render_template('add_habit.html')

# Insert habit into DB
@app.route('/add', methods=['POST'])
def add():
    habit_name = request.form['habit_name']
    description = request.form['description']
    date = request.form['date']
    
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO habits (habit_name, description, date) VALUES (?, ?, ?)",
        (habit_name, description, date)
    )
    conn.commit()
    conn.close()
    
    return redirect('/')

# Mark habit as complete
@app.route('/complete/<int:id>')
def complete(id):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute("UPDATE habits SET status='Completed' WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect('/')

# Delete habit
@app.route('/delete/<int:id>')
def delete(id):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute("DELETE FROM habits WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
