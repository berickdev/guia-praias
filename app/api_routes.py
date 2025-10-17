from flask import Blueprint
from .models import Usuario, Praia, Comentario

api_bp = Blueprint('api', __name__, url_prefix='api')