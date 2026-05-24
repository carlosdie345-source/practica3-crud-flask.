from flask import Blueprint, render_template, request, redirect, url_for
from models.curso import Curso, db

curso_bp = Blueprint('curso', __name__)

#READ - Listar cursos

@curso_bp.route('/')
def index():
    cursos = Curso.query.all()
    return render_template('cursos/index.html', cursos=cursos)

#CREATE - Agregar nuevo curso
@curso_bp.route('/crear', methods=['GET'])
def crear():
    return render_template('cursos/crear.html')

#GUARDAR - Guardar nuevo curso
@curso_bp.route('/crear', methods=['POST'])
def guardar():
    nuevo = Curso(
        nombre_curso=request.form['nombre_curso'],
        instructor=request.form['instructor'],
        creditos=int(request.form['creditos']),
        cupos_maximo=int(request.form['cupos_maximo'])
    )
    
    db.session.add(nuevo)
    db.session.commit()
    return redirect(url_for('curso.index'))

#UPDATE - Editar curso
@curso_bp.route('/editar/<int:id>', methods=['GET'])
def editar(id):
    curso = Curso.query.get_or_404(id)
    return render_template('cursos/editar.html', curso=curso)

@curso_bp.route('/editar/<int:id>', methods=['POST'])
def actualizar(id):
    curso = Curso.query.get_or_404(id)

    curso.nombre_curso=request.form['nombre_curso']
    curso.instructor=request.form['instructor']
    curso.creditos=int(request.form['creditos'])
    curso.cupos_maximo=int(request.form['cupos_maximo'])

    db.session.commit()
    return redirect(url_for('curso.index'))

#DELETE - Eliminar curso

@curso_bp.route('/eliminar/<int:id>', methods=['POST'])
def eliminar(id):
    curso = Curso.query.get_or_404(id)
    db.session.delete(curso)
    db.session.commit()

    return redirect(url_for('curso.index'))