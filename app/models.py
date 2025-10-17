from . import db
from sqlalchemy.orm import relationship

class Usuario(db.Model):
    __tablename__ = 'usuario'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), nullable=False, unique=True)
    email = db.Column(db.String(100), nullable=False, unique=True)
    password_hash = db.Column(db.String(200))
    comentarios = relationship('Comentario', backref='autor', lazy=True)

class Praia(db.Model):
    __tablename__ = 'praias'
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100))
    cidade = db.Column(db.String(100))
    descricao = db.Column(db.String(200))
    url_fotos = db.Column(db.String(200))
    comentarios = relationship('Comentario', backref='praia', lazy=True)

class Comentario(db.Model):
    __tablename__ = 'comentarios'
    id = db.Column(db.Integer, primary_key=True)
    texto = db.Column(db.String(400))
    data_criacao = db.Column(db.DateTime(timezone=True))
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuario.id'))
    praia_id = db.Column(db.Integer, db.ForeignKey('praias.id'))
