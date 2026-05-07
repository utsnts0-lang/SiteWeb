from flask import Flask, render_template, request, jsonify
from flask_socketio import SocketIO, emit
import json
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'roblox-secret-key-2024'
socketio = SocketIO(app, cors_allowed_origins="*")

DATA_FILE = 'site_data.json'
ACCESS_CODE = 'add mika'

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {"sections": [], "styles": {}}

def save_data(data):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/check-code', methods=['POST'])
def check_code():
    code = request.json.get('code', '').strip().lower()
    if code == ACCESS_CODE.lower():
        return jsonify({'success': True})
    return jsonify({'success': False})

@app.route('/api/load')
def load():
    return jsonify(load_data())

@app.route('/api/save', methods=['POST'])
def save():
    data = request.json
    save_data(data)
    # Broadcast to ALL connected clients
    socketio.emit('site_updated', data)
    return jsonify({'success': True})

if __name__ == '__main__':
    print("=" * 50)
    print("  ROBLOX SITE CMS - Démarrage...")
    print("  Ouvre: http://localhost:5000")
    print("  Code éditeur: add mika")
    print("=" * 50)
    socketio.run(app, debug=True, host='0.0.0.0', port=5000)
