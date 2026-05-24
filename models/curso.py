from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Curso(db.Model):

    __tablename__ = 'cursos'

    id = db.Column(db.Integer, primary_key=True)
    nombre_curso = db.Column(db.String(100), nullable=False)
    instructor = db.Column(db.String(100), nullable=True)
    creditos = db.Column(db.Integer, nullable=False)
    cupos_maximo = db.Column(db.Integer, nullable=False)

    def __repr__(self):
        return f'<Curso {self.id} - {self.nombre_curso}>'