import sqlite3 # Biblioteca para trabalhar com banco de dados SQL.
import os # Biblioteca para gerenciar arquivos do sistema.

def iniciar_banco():
    # Garante que o banco seja criado dentro da pasta 'backend'.
    caminho_banco = os.path.join(os.path.dirname(__file__), 'cupcakes.db')
    conexao = sqlite3.connect(caminho_banco) # Cria o banco de dados se ele não existir.
    cursor = conexao.cursor()

    # 1. Cria a tabela de produtos incluindo as categorias.
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS cupcakes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            categoria TEXT NOT NULL,
            nome TEXT NOT NULL,
            descricao TEXT NOT NULL,
            preco REAL NOT NULL,
            estoque INTEGER NOT NULL
        )    
    ''')
    
    # 2. Verifica se a tabela já tem cupcakes cadastrados.
    cursor.execute('SELECT COUNT(*) FROM cupcakes')
    quantidade = cursor.fetchone()[0]

    # 3. Aplicação condicional IF: só insere os sabores se o banco estiver vazio.
    if quantidade == 0:
        sabores_oficiais = [
            # Tradicionais.
            ("TRADICIONAIS", "Baunilha", "Recheio de creme de avelã", 5.00, 30),
            ("TRADICIONAIS", "Chocolate", "Cobertura de ganache de chocolate", 5.00, 30),
            ("TRADICIONAIS", "Red Velvet", "Cobertura de cream cheese com sabor de cacau", 10.00, 20),

            # Salgados.
            ("SALGADOS", "Presunto e Queijo", "Presunto finissimo em cubos e queijo cheddar", 8.00, 25),
            ("SALGADOS", "Calabresa", "Calabresa acebolada", 8.00, 25),
            ("SALGADOS", "Queijo", "Queijo mussarela", 10.00, 25),

            #Frutados.
            ("FRUTADOS", "Morango", "Morango com creme de chocolate", 10.00, 20),
            ("FRUTADOS", "Limão", "Limão siciliano com merengue", 10.00, 20),
            ("FRUTADOS", "Laranja", "Laranja com ganache tradicional", 10.00, 20),

            # Gourmet.
            ("GOURMET", "Churros", "Doce de leite com canela", 15.00, 15),
            ("GOURMET", "Cappuccino", "Notas de café intensidade 8 com leite ninho", 15.00, 15),
            ("GOURMET", "Erupção", "Leite ninho com amendoim", 15.00, 15),

            # Diet.
            ("DIET", "Sem açúcar", "Açúcar de beterraba com geléia de figo", 20.00, 15),
            ("DIET", "Vegano", "Farinha de arroz, soja, broto de feijão e ervilha", 20.00, 15),
            ("DIET", "Vegetariano", "Brocólis, queijo de búfala e cenoura", 20.00, 15),
        ]

        # 4. Laço de repetição FOR: Salva cada um dos 15 sabores no banco de dados.
        for item in sabores_oficiais:
            cursor.execute('''
                INSERT INTO cupcakes (categoria, nome, descricao, preco, estoque)
                VALUES (?, ?, ?, ?, ?)
            ''', item)
        
        print("✅ Os 15 sabores oficiais (5 categorias) foram cadastrados com sucesso!")
    else:
        print("⚠️ O banco de dados já está atualizado com os sabores.")

    conexao.commit()
    conexao.close()

if __name__ == '__main__':
    iniciar_banco()
