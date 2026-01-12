import sqlite3
from flask import Flask, render_template, request

app = Flask(__name__)

# Función para conectarse a la base de datos
def get_db_connection():
    conn = sqlite3.connect('base_de_datos.db')
    conn.row_factory = sqlite3.Row # Esto ayuda a manejar los datos más fácil
    return conn

# Función para crear la tabla (solo se ejecuta una vez al inicio)
def init_db():
    conn = get_db_connection()
    # Aquí está tu código SQL: Crear tabla si no existe
    conn.execute('CREATE TABLE IF NOT EXISTS firmas (id INTEGER PRIMARY KEY, nombre TEXT, fecha TEXT)')
    conn.close()

# Iniciamos la base de datos antes de arrancar
init_db()

@app.route('/', methods=['GET', 'POST'])
def home():
    conn = get_db_connection()

    if request.method == 'POST':
        nombre_usuario = request.form.get('nombre')
        fecha_usuario = request.form.get('fecha')

        if nombre_usuario and fecha_usuario:
            # SQL: Insertar el nombre en la tabla
            conn.execute('INSERT INTO firmas (nombre, fecha) VALUES (?, ?)', (nombre_usuario, fecha_usuario))
            conn.commit() # ¡Importante! Confirmar los cambios
    
    # SQL: Traer todas las firmas guardadas
    firmas_db = conn.execute('SELECT * FROM firmas').fetchall()
    conn.close()
    
    return render_template('index.html', lista_firmas=firmas_db)

if __name__ == '__main__':
    app.run(debug=True)