import uuid
from flask import Flask, request, jsonify, abort
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import exc

app = Flask(__name__)

# Configuracao SQLite (para SQL Server trocar URI)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///pacientes.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


# --------------------------
#  Modelo Paciente (UUID)
# --------------------------
class Paciente(db.Model):
    id = db.Column(
        db.String(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )
    nome = db.Column(db.String(100), nullable=False)
    cpf = db.Column(db.String(11), unique=True, nullable=False)
    data_nascimento = db.Column(db.String(10), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=True)

    def to_dict(self):
        return {
            'id': self.id,
            'nome': self.nome,
            'cpf': self.cpf,
            'data_nascimento': self.data_nascimento,
            'email': self.email
        }


# --------------------------
#  Validacao ANVISA simples
# --------------------------
def validar_dados_paciente(data, is_update=False):
    erros = []
    campos_obrigatorios = ['nome', 'cpf', 'data_nascimento']

    for campo in campos_obrigatorios:
        if campo not in data or not data.get(campo).strip():
            erros.append(
                f"O campo '{campo}' é obrigatorio e não pode ser vazio."
            )

    if 'cpf' in data and data['cpf'] and len(data['cpf']) != 11:
        erros.append("O CPF deve ter 11 digitos.")

    if erros:
        return {'erros': erros}

    return True


# --------------------------
#  Criar tabelas
# --------------------------
with app.app_context():
    db.create_all()


# --------------------------
#  POST - Criar paciente
# --------------------------
@app.route('/api/pacientes', methods=['POST'])
def criar_paciente():
    dados = request.get_json()

    validacao = validar_dados_paciente(dados)
    if validacao is not True:
        return jsonify(validacao), 400

    novo_paciente = Paciente(
        nome=dados['nome'],
        cpf=dados['cpf'],
        data_nascimento=dados['data_nascimento'],
        email=dados.get('email')
    )

    try:
        db.session.add(novo_paciente)
        db.session.commit()
        return jsonify(novo_paciente.to_dict()), 201
    except exc.IntegrityError:
        db.session.rollback()
        return jsonify(
            {"erro": "CPF ou Email já está em uso."}
        ), 409


# --------------------------
#  GET - Lista com filtros
# --------------------------
@app.route('/api/pacientes', methods=['GET'])
def listar_pacientes():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)

    nome_filtro = request.args.get('nome')
    cpf_filtro = request.args.get('cpf')

    query = Paciente.query

    if nome_filtro:
        query = query.filter(Paciente.nome.like(f'%{nome_filtro}%'))

    if cpf_filtro:
        query = query.filter_by(cpf=cpf_filtro)

    pacientes_paginados = query.paginate(
        page=page,
        per_page=per_page,
        error_out=False
    )

    pacientes_list = [
        p.to_dict() for p in pacientes_paginados.items
    ]

    return jsonify({
        'pacientes': pacientes_list,
        'total_itens': pacientes_paginados.total,
        'total_paginas': pacientes_paginados.pages,
        'pagina_atual': pacientes_paginados.page
    })


# GET - Detalhar paciente
@app.route('/api/pacientes/<string:id>', methods=['GET'])
def obter_paciente(id):
    paciente = Paciente.query.get(id)

    if paciente is None:
        abort(404, description="Paciente não encontrado")

    return jsonify(paciente.to_dict())

#  PUT - Atualizar paciente



@app.route('/api/pacientes/<string:id>', methods=['PUT'])

def atualizar_paciente(id):
    paciente = Paciente.query.get(id)

    if paciente is None:
        abort(404, description="Paciente não encontrado")

    dados = request.get_json()
    validacao = validar_dados_paciente(dados, is_update=True)

    if validacao is not True:
        return jsonify(validacao), 400

    if 'nome' in dados and dados['nome'].strip():
        paciente.nome = dados['nome']

    if 'data_nascimento' in dados and dados['data_nascimento'].strip():
        paciente.data_nascimento = dados['data_nascimento']

    if 'email' in dados:
        paciente.email = dados['email'] if dados['email'] else None

    try:
        db.session.commit()
        return jsonify(paciente.to_dict())
    except exc.IntegrityError:
        db.session.rollback()
        return jsonify(
            {"erro": "Email já está sendo usado por outro paciente."}
        ), 409


# --------------------------
#  DELETE - Excluir paciente
# --------------------------
@app.route('/api/pacientes/<string:id>', methods=['DELETE'])
def deletar_paciente(id):
    paciente = Paciente.query.get(id)

    if paciente is None:
        abort(404, description="Paciente não encontrado")

    db.session.delete(paciente)
    db.session.commit()

    return jsonify(
        {"mensagem": f"Paciente ID {id} excluido com sucesso."}
    ), 200


# --------------------------
#  Executar servidor
# --------------------------
if __name__ == '__main__':
    with app.app_context():
        db.create_all()

    app.run(debug=True)
