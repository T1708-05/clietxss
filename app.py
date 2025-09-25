
from flask import Flask, render_template, request, redirect, make_response
import json
import os

app = Flask(__name__)
app.secret_key = "xss-lab-secret"
DATA_FILE = 'data.json'

def load_data():
    with open(DATA_FILE, 'r') as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

@app.route('/', methods=['GET', 'POST'])
def index():
    user_id = request.cookies.get('user_id')
    if not user_id:
        return redirect('/login')

    data = load_data()
    user = next((u for u in data['users'] if u['id_hash'] == user_id), None)
    if not user:
        return redirect('/login')

    if request.method == 'POST':
        comment = request.form['comment']
        data['comments'].append({"user_id": user['id'], "comment": comment})
        save_data(data)

    comments = []
    for c in data['comments']:
        u = next(u for u in data['users'] if u['id'] == c['user_id'])
        comments.append({
            "username": u['username'],
            "id_hash": u['id_hash'],
            "comment": c['comment']
        })

    return render_template('index.html', comments=comments, user=user)

@app.route('/login', methods=['GET', 'POST'])
def login():
    data = load_data()
    error = None
    if request.method == 'POST':
        login_id = request.form['login_id']
        user = next((u for u in data['users'] if u['id_hash'] == login_id), None)
        if user:
            resp = make_response(redirect('/'))
            resp.set_cookie('user_id', login_id)
            return resp
        else:
            error = "ID không đúng"
    return render_template('login.html', error=error)

@app.route('/register', methods=['GET', 'POST'])
def register():
    data = load_data()
    message = None
    if request.method == 'POST':
        username = request.form['username']
        id_hash = request.form['id_hash']
        if any(u['username'] == username or u['id_hash'] == id_hash for u in data['users']):
            message = "Username hoặc ID đã tồn tại."
        else:
            new_id = max([u['id'] for u in data['users']] + [0]) + 1
            data['users'].append({"id": new_id, "username": username, "id_hash": id_hash})
            save_data(data)
            message = "Đăng ký thành công! Dùng ID để đăng nhập."
    return render_template('register.html', message=message)

if __name__ == '__main__':
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'w') as f:
            json.dump({"users": [], "comments": []}, f)
    app.run(debug=True)
