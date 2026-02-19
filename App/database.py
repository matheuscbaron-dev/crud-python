import sqlite3

DATABASE_NAME = "users.db"


def get_connection():
    return sqlite3.connect(DATABASE_NAME)

def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            email TEXT NOT NULL UNIQUE,
            telefone TEXT NOT NULL CHECK(length(telefone) = 11) UNIQUE,
            idade INTEGER CHECK(idade>=16),
            cpf TEXT NOT NULL UNIQUE,
            ativo INTEGER DEFAULT 1,
            data_de_criacao TEXT NOT NULL
        );
    """)

    conn.commit()
    conn.close()