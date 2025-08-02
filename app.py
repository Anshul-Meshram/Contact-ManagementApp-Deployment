# .\venv\Scripts\Activate
# python app.py
from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# Database setup
def init_db():
    with sqlite3.connect("contact.db") as conn:
        cursor = conn.cursor()
        cursor.execute('''CREATE TABLE IF NOT EXISTS contacts (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            name TEXT NOT NULL,
                            phone TEXT NOT NULL,
                            email TEXT)''')
        conn.commit()

init_db()

# Home page - Show all contacts
@app.route('/')
def index():
    with sqlite3.connect("contact.db") as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM contacts")
        contacts = cursor.fetchall()
    return render_template("index.html", contacts=contacts)

# Add new contact
@app.route('/add', methods=['GET', 'POST'])
def add_contact():
    if request.method == 'POST':
        name = request.form['name']
        phone = request.form['phone']
        email = request.form['email']

        with sqlite3.connect("contact.db") as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO contacts (name, phone, email) VALUES (?, ?, ?)", (name, phone, email))
            conn.commit()

        return redirect(url_for('index'))  # Redirects to homepage after adding

    return render_template("add_contact.html")

# Edit contact
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_contact(id):
    with sqlite3.connect("contact.db") as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM contacts WHERE id = ?", (id,))
        contact = cursor.fetchone()

    if not contact:
        return "contact not found", 404  # Redirect if contact not found

    if request.method == 'POST':
        name = request.form['name']
        phone = request.form['phone']
        email = request.form['email']

        with sqlite3.connect("contact.db") as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE contacts SET name = ?, phone = ?, email = ? WHERE id = ?", (name, phone, email, id))
            conn.commit()

        return redirect(url_for('index'))

    return render_template("edit_contact.html", contact=contact)

# Delete contact
@app.route('/delete/<int:id>')
def delete_contact(id):
    with sqlite3.connect("contact.db") as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM contacts WHERE id = ?", (id,))
        conn.commit()

    return redirect(url_for('index'))

if __name__ == "__main__":
    app.run(debug=True, port=5000)
