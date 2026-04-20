from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        email = request.form.get('email')
        mensaje = request.form.get('mensaje')
        
        return render_template('contacto_exito.html', 
                               nombre=nombre, 
                               email=email, 
                               mensaje=mensaje)
    
    proyectos = [
        {'nombre': 'Sistema de Ventas', 'descripcion': 'Aplicacion web para gestion de ventas con Flask y MySQL', 'tecnologias': 'Flask, MySQL, Tailwind'},
        {'nombre': 'API RESTful', 'descripcion': 'API para gestion de usuarios con autenticacion JWT', 'tecnologias': 'Flask, JWT, PostgreSQL'},
        {'nombre': 'App de Tareas', 'descripcion': 'Gestor de tareas con notificaciones en tiempo real', 'tecnologias': 'Flask, Socket.IO, SQLite'},
    ]
    
    habilidades = [
        {'nombre': 'Python', 'nivel': 90},
        {'nombre': 'Flask', 'nivel': 85},
        {'nombre': 'JavaScript', 'nivel': 75},
        {'nombre': 'HTML/CSS', 'nivel': 80},
        {'nombre': 'SQL', 'nivel': 70},
        {'nombre': 'Git/GitHub', 'nivel': 85},
    ]
    
    return render_template('index.html', 
                           nombre_estudiante="Franklin Vladimir Mendoza Quispe",
                           carnet="8342611",
                           semestre="7mo C",
                           proyectos=proyectos,
                           habilidades=habilidades)

if __name__ == '__main__':
    app.run(debug=True)