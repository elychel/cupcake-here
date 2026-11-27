from flask import Flask, jsonify, request
from flask_cors import CORS
import sqlite3
import os
from database import iniciar_banco

# Inicializa a aplicação Flask.
app = Flask(__name__)
CORS(app) # Libera o acesso do Front-end ao Back-end.

# Garante que o banco de dados e a tabela de pedidos existam ao iniciar a aplicação.
iniciar_banco()

def conectar_banco():
    caminho_banco = os.path.join(os.path.dirname(__file__), 'cupcakes.db')
    conexao = sqlite3.connect(caminho_banco)
    conexao.row_factory = sqlite3.Row # Permite acessar colunas pelo nome.
    return conexao

def criar_tabela_pedidos():
    conexao = conectar_banco()
    cursor = conexao.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS pedidos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_nome TEXT NOT NULL,
            itens TEXT NOT NULL,
            valor_total REAL NOT NULL,
            forma_pagamento TEXT NOT NULL,
            status TEXT DEFAULT 'Recebido'
        )
    ''')
    conexao.commit()
    conexao.close()

criar_tabela_pedidos()

# Rota 1: Listar todos os cupcakes ou filtrar por categoria.
@app.route('/api/cupcakes', methods=['GET'])
def listar_cupcakes():
    categoria = request.args.get('categoria') # Pega o filtro da URL, se houver.
    conexao = conectar_banco()
    cursor = conexao.cursor()

    if categoria:
        cursor.execute('SELECT * FROM cupcakes WHERE categoria = ?', (categoria.upper(),))
    else:
        cursor.execute('SELECT * FROM cupcakes')

    linhas = cursor.fetchall()
    conexao.close()

    # Transforma os resultados do banco em uma lista de dicionários (JSON).
    lista_cupcakes = []
    for linha in linhas:
        lista_cupcakes.append({
            "id": linha["id"],
            "categoria": linha["categoria"],
            "nome": linha["nome"],
            "descricao": linha["descricao"],
            "preco": linha["preco"],
            "estoque": linha["estoque"]
        })

    return jsonify(lista_cupcakes)

# Rota 2: Receber e salvar um novo pedido finalizado na sacola de compras.
@app.route('/api/pedidos', methods=['POST'])
def criar_pedido():
    dados = request.get.json() # Recebe os dados do pedido em formato JSON.

    cliente_nome = dados.get('cliente_nome', 'Cliente App')
    itens = dados.get('itens', '')
    valor_total = dados.get('valor_total', 0.0)
    forma_pagamento = dados.get|('forma_pagamento', 'Pix')

    conexao = conectar_banco()
    cursor = conexao.cursor()
    cursor.execute('''
        INSERT INTO pedidos (cliente_nome, itens, valor_total, forma_pagamento)
        VALUES (?, ?, ?, ?)
    ''', (cliente_nome, str(itens), valor_total, forma_pagamento))
    
    pedido_id = cursor.lastrowid
    conexao.commit()
    conexao.close()
    
    return jsonify({
        "mensagem": "Pedido registrado com sucesso!",
        "pedido_id": pedido_id
    }), 201

# Inicia o servidor local na porta 5000.
if __name__ == '__main__':
    print("🚀 Servidor Back-end do Cupcake Here rodando em http://127.0.0.1:5000")
    app.run(debug=True, port=5000)