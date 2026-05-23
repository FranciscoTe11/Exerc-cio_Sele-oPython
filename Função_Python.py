def cadastrar_jogador(selecao: dict, nome: str, posicao: str, clube: str):

    posicoes = ["GOLEIRO", "ZAGUEIRO", "LATERAL", "MEIA", "ATACANTE"]
    if posicao in posicoes:
        jogador = {
        "nome" : nome,
        "posicao" : posicao,
        "clube" : clube
        }
        selecao["jogadores"].append(jogador)
        print("Jogador cadastrado")
    else:
        print("Cadastro não realizado, revise a posição")
        return selecao

    def formatar_jogador(jogador):
        msg = f"{jogador['nome']} ({jogador['clube']}) - {jogador['posicao']}"
        return msg

    def listar_todos(selecao):
        for jogador in selecao["jogadores"]:
            print(formatar_jogador(jogador))

    def listar_por_posicao(selecao, posicao):
        for jogador in selecao["jogadores"]:
            if jogador["posicao"] == posicao:
                print(formatar_jogador(jogador))