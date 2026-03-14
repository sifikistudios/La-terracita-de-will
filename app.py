from flask import Flask, render_template
from flask_socketio import SocketIO, send
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)
# Configuración de SirWilliam Chat
app.config['SECRET_KEY'] = 'sir_william_noble_secret'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///sirwilliam.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
socketio = SocketIO(app, cors_allowed_origins="*")

# Base de datos para guardar la historia de los caballeros
class Mensaje(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    usuario = db.Column(db.String(50))
    texto = db.Column(db.String(500))
    color = db.Column(db.String(20))

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('message')
def handle_message(data):
    # Guardamos los datos desglosados
    nuevo = Mensaje(
        usuario=data.get('usuario'), 
        texto=data.get('msg'), 
        color=data.get('color')
    )
    db.session.add(nuevo)
    db.session.commit()
    
    # Reenviamos el objeto completo a todos
    send(data, broadcast=True)

@socketio.on('connect')
def handle_connect():
    # Enviamos los últimos 20 mensajes al entrar
    historial = Mensaje.query.order_by(Mensaje.id.desc()).limit(20).all()
    for m in reversed(historial):
        send({'usuario': m.usuario, 'msg': m.texto, 'color': m.color})

if __name__ == '__main__':
    socketio.run(app, debug=True)