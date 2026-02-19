from database import get_connection

def create_user_repository(nome, email,telefone,idade,cpf,date):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO users (name, email, telefone, idade, cpf, data_de_criacao)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (nome, email, telefone, idade, cpf, date))

    conn.commit()
    conn.close()

def update_ser_repository(id, tipo_dado, novo_dado):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(f"""
        UPDATE users
        SET {tipo_dado} = ?
        WHERE id = ?
    """, (novo_dado, id))

    conn.commit()
    conn.close()

def delete_user_repository(id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM users WHERE id = ?
    """, (id,))

    conn.commit()
    conn.close()

def get_user_by_name(name):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM users WHERE name = ?
    """,(name,))

    user = cursor.fetchone()

    conn.close()
    return user

def get_user_by_email(email):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM users WHERE email = ?
    """, (email,))

    user = cursor.fetchone()

    conn. close()
    return user

def get_user_by_telefone(telefone):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM users WHERE telefone = ?
    """,(telefone,))

    user = cursor.fetchone()

    conn.close()
    return user

def get_user_by_cpf(cpf):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM users WHERE cpf = ?
    """,(cpf,))

    user = cursor.fetchone()

    conn.close()
    return user