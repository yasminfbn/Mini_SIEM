import sqlite3

# cria/conecta ao banco
conn = sqlite3.connect("alerts.db")

# cria cursor
cursor = conn.cursor()

# cria tabela
cursor.execute("""
CREATE TABLE IF NOT EXISTS alerts(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT,
    event TEXT,
    ip TEXT
)
""")

# salva alterações
conn.commit()

# fecha conexão
conn.close()

print("Banco criado com sucesso!")