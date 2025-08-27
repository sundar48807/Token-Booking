from flask import Flask, render_template, redirect, url_for
import datetime
import sqlite3

app = Flask(__name__)

# --- Database Setup ---
def init_db():
    conn = sqlite3.connect("tokens.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS tokens
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  date TEXT,
                  token_number INTEGER)''')
    conn.commit()
    conn.close()

init_db()

# --- Functions ---
def book_token():
    today = datetime.date.today().isoformat()
    conn = sqlite3.connect("tokens.db")
    c = conn.cursor()

    # Find last token for today
    c.execute("SELECT MAX(token_number) FROM tokens WHERE date=?", (today,))
    last_token = c.fetchone()[0]
    new_token = 1 if last_token is None else last_token + 1

    # Save new token
    c.execute("INSERT INTO tokens (date, token_number) VALUES (?, ?)", (today, new_token))
    conn.commit()
    conn.close()

    return new_token

def get_today_tokens():
    today = datetime.date.today().isoformat()
    conn = sqlite3.connect("tokens.db")
    c = conn.cursor()
    c.execute("SELECT token_number FROM tokens WHERE date=?", (today,))
    tokens = [row[0] for row in c.fetchall()]
    conn.close()
    return tokens

# --- Routes ---
@app.route("/")
def home():
    today_tokens = get_today_tokens()
    return render_template("index.html", tokens=today_tokens)

@app.route("/book")
def book():
    new_token = book_token()
    return render_template("success.html", token=new_token)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
