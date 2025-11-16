from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    # Datos personales
    datos = {
        'nombre': 'Samuel',
        'apellidos': ['De La', 'Cruz', 'Lega'],
        'materias': ['INF-350-01', 'INF-422-02', 'INF-159-01'],
        'hobbies': ['Programación', 'Videojuegos', 'Lectura', 'Música']
    }
    return render_template('index.html', datos=datos)

if __name__ == '__main__':
    app.run(debug=True)
