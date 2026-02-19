import sqlite3
from datetime import datetime
from zoneinfo import ZoneInfo
from repository import (create_user_repository,
                        update_ser_repository,
                        delete_user_repository,
                        get_user_by_email,
                        get_user_by_cpf,
                        get_user_by_name,
                        get_user_by_telefone
                        )

def create_user_service(nome, email, telefone, idade, cpf):

    current_date = datetime.now(ZoneInfo("America/Sao_Paulo"))
    formatted_current_date = current_date.strftime("%d/%m/%Y %H:%M:%S")

    validate_name_service(nome)
    validate_email_service(email)
    validate_telefone_service(telefone)
    validate_age_service(idade)
    validate_cpf_service(cpf)

    telefone_limpo = format_str_default(telefone)
    cpf_limpo = format_str_default(cpf)
    idade = int(idade)

    try:
        create_user_repository(nome, email, telefone_limpo, idade, cpf_limpo, formatted_current_date)
    except sqlite3.IntegrityError:
        raise ValueError("Dado já existente!")
    
def read_user_by_cpf_service(cpf):
    cpf_limpo = format_str_default(cpf)

    if len(cpf_limpo) != 11:
        raise ValueError("CPF inválido!")
    
    user = get_user_by_cpf(cpf_limpo)

    if user:
        return user
    else:
        raise ValueError("Usuário não cadastrado!")

def update_user_service(cpf,tipo_dado,novo_dado):
    user = get_user_by_cpf(cpf)
    
    if user:
        id = user[0]

        if tipo_dado == "email":
            validate_email_service(novo_dado)

        if tipo_dado == "telefone":
            novo_dado = format_str_default(novo_dado)
            validate_telefone_service(novo_dado)
            
        if tipo_dado == "idade":
            validate_age_service(novo_dado)

        update_ser_repository(id, tipo_dado, novo_dado)
    else: 
        raise ValueError("Usuário não cadastrado!")

def delete_user_service(cpf):
    cpf_limpo = format_str_default(cpf)

    if len(cpf_limpo) != 11:
        raise ValueError("CPF inválido!")
    
    user = get_user_by_cpf(cpf_limpo)

    if user:
        id = user[0]
        delete_user_repository(id)
        return 1
    else:
        raise ValueError("Usuário não cadastrado!")
    
def format_str_default(dado):
    dado_atualizado = "".join(filter(str.isdigit, dado))
    return dado_atualizado

def validate_name_service(name):
    if get_user_by_name(name):
        raise ValueError("Nome do usuário já cadastrado!")

def validate_email_service(email):
    if "@" not in email or "." not in email:
        raise ValueError("Email inválido!")
    elif get_user_by_email(email):
        raise ValueError("Email já cadastrado!")

def validate_telefone_service(telefone):
    telefone_limpo = format_str_default(telefone)
    
    if len(telefone_limpo) != 11:
        raise ValueError("Telefone inválido! Deve seguir o seguinte formato: (12) 34567-8899")
    elif get_user_by_telefone(telefone_limpo):
        raise ValueError("Telefone já cadastrado!")

def validate_age_service(idade):
    try:
        idade = int(idade)
        if idade <= 16:
            raise  ValueError("Idade do usuário menor que a mínima exigida de 16 anos!")
    except ValueError:
        raise ValueError("Idade inválida!")

def validate_cpf_service(cpf):
    cpf_limpo = format_str_default(cpf)

    if len(cpf_limpo) != 11:
        raise ValueError("CPF inválido!")
    elif get_user_by_cpf(cpf_limpo):
        raise ValueError("CPF de usuário já cadastrado!")