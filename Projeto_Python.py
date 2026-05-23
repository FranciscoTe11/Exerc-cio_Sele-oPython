from fun import *

selecao = {"Seleção" : "Brasileira",
"País" : "Brasil",
"Ano" : "2026",
"jogadores": []}

while True:
    print("======== MENU =========|\n"
    "1. Cadastrar Jogador   |\n"
    "2. Listar Todos        |\n"
    "3. Filtrar por posição |\n"
    "4. Sair                |\n"
    "=======================|\n")

    opcao = input("Escolha uma opção (Número): ")

    match(opcao):
        case "1":
            nome = input("Digite o nome do jogador")
            posicao = input("Digite a posição do jogador: ").upper()
            clube = input("Digite o clube do jogador: ")
            selecao = cadastrar_jogador(selecao, nome, posicao, clube)
            case "2":
                listar_todos(selecao)
                case "3":
                    posicao = input("Digite a posição para filtrar: ").upper()
                    listar_por_posicao(selecao, posicao)
                    case "4":
                        print("Encerrando programa...")
                        break
                        case _:
                            print("Comando inválido")