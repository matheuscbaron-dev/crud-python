import os
import time
from database import create_table
from services import (
    create_user_service,
    read_user_by_cpf_service,
    update_user_service,
    delete_user_service,
    validate_name_service,
    validate_email_service,
    validate_telefone_service,
    validate_age_service,
    validate_cpf_service
    )

def main_menu():
    print("\n-------- MENU --------\n")
    print("1 - Cadastrar usuário")
    print("2 - Pesquisar usuário")
    print("3 - Atualizar usuário")
    print("4 - Remover usuário")
    print("5 - Sair")

def sub_menu_update(nome):
    print("\n----- SUB MENU -----\n")
    print(f" Usuário: {nome}\n")
    print("1 - Email")
    print("2 - Telefone")
    print("3 - Idade")
    print("4 - Alterar status do usuário")
    print("5 - voltar")

def sub_menu_status(nome):
    print("\n----- SUB MENU ----- \n")
    print(f" Usuário : {nome}\n")
    print("1 - Ativar usuário")
    print("2 - Desativar usuário")
    print("3 - voltar")

def create_user():
    clear()

    try:
        nome = input("\n Nome: ")
        validate_name_service(nome)
        email = input(" Email: ")
        validate_email_service(email)
        telefone = input(" Telefone: ")
        validate_telefone_service(telefone)
        idade = input(" Idade: ")
        validate_age_service(idade)
        cpf = input(" CPF: ")
        validate_cpf_service(cpf)

        create_user_service(nome,email,telefone,idade,cpf)
        clear()
        print("\n Usuário cadastrado com sucesso!")
        input("")
    except ValueError as e:
        clear()
        print(f"\n Erro: {e}")
        input("\nPressione Enter ....")
        return

def read_user():
    clear()
    cpf = input("\n Informe o CPF: ")
    try:
        user = read_user_by_cpf_service(cpf)
        clear()
    except ValueError as e:
        clear()
        print(f"\n Erro: {e}")
        input("\nPressione Enter ....")
        return
    
    telefone_formatado = f"({user[3][:2]}) {user[3][2:7]}-{user[3][7:]}"
    cpf_formato = f"{user[5][:3]}.{user[5][3:6]}.{user[5][6:9]}-{user[5][9:]}"
    
    if user[6] == 1:
        status = "Ativo"
    elif user[6] == 0:
        status = "Desativado"
    else:
        status = "Status inválido"
    
    print(f"\n Nome: {user[1]}")
    print(f" Email: {user[2]}")
    print(f" Telefone: {telefone_formatado}")
    print(f" Idade: {user[4]}")
    print(f" CPF: {cpf_formato}")
    print(f" Status: {status}")
    print(f" Data de cadastramento: {user[7]}")
    input("\n")

def update_user():
    clear()
    cpf = input("\n Informe o CPF: ")

    try:
        user = read_user_by_cpf_service(cpf)
        clear()
    except ValueError as e:
        clear()
        print(f"\n Erro: {e}")
        input("\nPressione Enter ....")
        return
    
    nome = user[1]
    
    while True:
        clear()
        user = read_user_by_cpf_service(cpf)
        sub_menu_update(nome)
        op = input("\n -> ")

        if op == "1":
            clear()
            print(f"\n Usuário : {nome}\n")
            email = input(" Digite o novo email: ")
            try:
                update_user_service(cpf, "email", email)
                clear()
                print("\n Email atualizado com sucesso!")
                input("")
            except ValueError as e:
                clear()
                print(f"\n Erro: {e}")
                input("\nPressione Enter ....")
            break

        if op == "2":
            clear()
            print(f"\n Usuário : {nome}\n")
            telefone = input(" Digite o novo telefone: ")
            try:
                update_user_service(cpf, "telefone", telefone)
                clear()
                print("\n Telefone atualizado com sucesso!")
                input("\n")
            except ValueError as e:
                clear()
                print(f"\n Erro: {e}")
                input("\nPressione Enter ....")
            break

        if op == "3":
            clear()
            print(f"\n Usuário : {nome}\n")
            idade = input(" Digite a nova idade: ")
            try:
                update_user_service(cpf, "idade", idade)
                clear()
                print("\n Idade atualizada com sucesso!")
                input("")
            except ValueError as e:
                clear()
                print(f"\n Erro: {e}")
                input("\nPressione Enter ....")
            break

        if op == "4":
            clear()
            sub_menu_status(nome)
            op_sub = input("\n -> ")

            if op_sub == "1":
                if user[6] == 0:
                    try:
                        update_user_service(cpf, "ativo", 1)
                        clear()
                        print("\n Usuário reativado com sucesso!")
                        input("")
                        break
                    except ValueError as e:
                        clear()
                        print(f"\n Erro: {e}")
                        input("\nPressione Enter ....")
                else:
                    clear()
                    print("\n O usuário já esta ativo!")
                    input("")

            elif op_sub == "2":
                if user[6] == 1:
                    try:
                        update_user_service(cpf, "ativo", 0)
                        clear()
                        print("\n Usuário desativado com sucesso!")
                        input("")
                        break
                    except ValueError as e:
                        clear()
                        print(f"\n Erro: {e}")
                        input("\nPressione Enter ....")
                else:
                    clear()
                    print("\n O usuário já esta desativado!")
                    input("")

            else:
                print("Opção inválida!")

        if op == "5":
            break
        else:
            print("Opção inválida!")

def delete_user():
    clear()
    cpf = input("\n Informe o CPF: ")

    try:
        delete_user_service(cpf)
        clear()
        print("\n Usuário removido com sucesso!")
        input("")
    except ValueError as e:
        clear()
        print(f"\n Erro: {e}")
        input("\nPressione Enter ....")
        return
    
def clear():
    os.system("cls" if os.name == "nt" else "clear")

def main():
    while True:
        clear()
        main_menu()
        op = input("\n -> ")

        if op == "1":
            create_user()
        elif op =="2":
            read_user()
        elif op == "3":
            update_user()
        elif op == "4":
            delete_user()
        elif op == "5":
            clear()
            print("Encerrando...")
            time.sleep(1)
            break
        else:
            print("Opção inválida!")
    
    clear()

if __name__ == "__main__":
    create_table()
    main()