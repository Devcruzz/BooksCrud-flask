from flask import Flask, jsonify, request
from livros_data import livros

# -------------------------------------------------------------------------------------------------------------------
# ANOTAÇÕES 
# 1. Objetivo ==> criar api para disponibilizar a consulta, criação, edição e exclusão de livros
# 2. URL-base ==> localhost
# 3. endpoints ==> 
    # localhost/livros (GET)
    # localhost/livros/id (GET)
    # localhost/livro/id (PUT)
    # localhost/livro/id (delete)
# 4. Recursos ==> livros
# --------------------------------------------------CONSULTA TODOS-----------------------------------------------------------------

app = Flask(__name__) #cria a instância da aplicação web.

# CONSULTAR (TODOS)
@app.route('/livros', methods=['GET'])
def obter_Livros():
    return jsonify(livros) # Retornando todos os livros

# --------------------------------------------------CONSULTA POR ID-----------------------------------------------------------------

# CONSULTAR (POR ID)
@app.route('/livros/<int:id>', methods=['GET'])
def obter_Livro_Id(id):
    for livro in livros:
        if livro.get('id') == id: # OBtendo um livro por id
            return jsonify(livro)

# ---------------------------------------------------EDITA POR ID-------------------------------------------------------------------

@app.route('/livros/<int:id>', methods=['PUT'])
def editar_livro_id(id):
    livro_alterado = request.get_json() # Captura a alteração feita pelo user
    for indice,livro in enumerate(livros):
        if livro.get('id') == id:
            livros[indice].update(livro_alterado)
            return jsonify(livros[indice])
    
# ----------------------------------------------------ADD NOVO LIVRO---------------------------------------------------------------

@app.route('/livros', methods=['POST'])
def new_Livro():
    new_Livro = request.get_json()
    livros.append(new_Livro) # add ao final um novo user quando passado.
    return jsonify(livros)

# ----------------------------------------------------EXCLUI LIVRO---------------------------------------------------------------

@app.route('/livros/<int:id>', methods=['DELETE'])
def delete_livro(id):
    for indice,livro in enumerate(livros):
        if livro.get('id') == id:
           del livros[indice]
    return jsonify(livros)


app.run(port=5000,host="localhost", debug=True)
