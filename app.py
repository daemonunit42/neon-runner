from flask import Flask, render_template, send_from_directory
from flask_socketio import SocketIO

app = Flask(__name__, static_folder='static', template_folder='templates')
app.static_folder = 'static'
socketio = SocketIO(app)

@app.route('/')
@app.route('/game')
def index():
    return render_template('index.html')

@app.route('/static/<path:filename>')
def serve_static(filename):
    return send_from_directory(app.static_folder, filename)

if __name__ == '__main__':
    socketio.run(app, debug=True)