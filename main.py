#ALUNO= JOSUÉ BATISTA DOS SANTOS - ADS - PUC-PR - TRABALHO DA ATIVIDADE SOMATIVA 2 - SEMANA 8

import json

#ORGANIZAÇÃO DOS ARQUIVOS JSON E CAMPOS NECESSÁRIOS PARA TODOS OS ITENS

ARQUIVOS = {
    "Estudante": "estudantes.json",
    "Professor": "professores.json",
    "Disciplina": "disciplinas.json",
    "Turma": "turmas.json",
    "Matricula": "matriculas.json"

}

CAMPOS = {
    "Estudante": ["codigo", "nome", "CPF"],
    "Professor": ["codigo", "nome", "CPF"],
    "Disciplina": ["codigo", "nome"],
    "Turma": ["codigo", "codigo_professor", "codigo_disciplina"],
    "Matricula": ["codigo_turma", "codigo_estudante"]
}


# Funções de persistência dos arquivos JSON


def salvar_lista_em_arquivo(lista, tipo):
    with open(ARQUIVOS[tipo], "w", encoding="utf-8") as f:  #f= file - arquivo
        json.dump(lista, f, ensure_ascii=False, indent=4) #indentação 4 para ficar mais organizado


def carregar_lista_do_arquivo(tipo):
    try:
        with open(ARQUIVOS[tipo], "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError: #tratamento de excessões
        return []


# Funções genéricas pensando em reaproveitamento das funções


def incluir_item(lista, tipo):
    print(f"----{tipo}----Incluir")
    item = {}

    for campo in CAMPOS[tipo]:
        try:
            valor = input(f"Informe o {campo}: ")
            item[campo] = int(valor) if "codigo" in campo else valor
        except:
            print("Valor inválido")
            return

    if tipo in ["Turma", "Matricula"]:
        for i in lista:
            for campo in CAMPOS[tipo]:
                if "codigo" in campo and i[campo] == item[campo]:
                    print(f"{tipo} com o mesmo código já existe.")
                    return

    lista.append(item)
    salvar_lista_em_arquivo(lista, tipo)
    print(f"{tipo} incluído(a) com sucesso.")


def listar_itens(lista, tipo):
    print(f"----{tipo}----Listar")
    if not lista:
        print("A lista está vazia.")
        return
    for item in lista:
        print(item)



def editar_item(lista, tipo):
    print(f"----{tipo}----Editar")

    if tipo == "Matricula":
        try:
            codigo_turma = int(input("Informe o código da turma: "))
            codigo_estudante = int(input("Informe o código do estudante: "))
        except:
            print("Valor inválido")
            return

        for item in lista:
            if item["codigo_turma"] == codigo_turma and item["codigo_estudante"] == codigo_estudante:
                for campo in CAMPOS[tipo]:
                    novo_valor = input(f"Digite o novo {campo} (antigo: '{item[campo]}'): ")
                    if novo_valor:
                        item[campo] = int(novo_valor) if "codigo" in campo else novo_valor
                salvar_lista_em_arquivo(lista, tipo)
                print(f"{tipo} editado com sucesso.")
                return

        print(f"{tipo} não encontrado.")
        return

    # Caso padrão: itens com campo "codigo"
    try:
        codigo = int(input("Informe o código do item que deseja editar: "))
    except:
        print("Valor inválido")
        return

    for item in lista:
        if item["codigo"] == codigo:
            for campo in CAMPOS[tipo]:
                novo_valor = input(f"Digite o novo {campo} (antigo: '{item[campo]}'): ")
                if novo_valor:
                    item[campo] = int(novo_valor) if "codigo" in campo else novo_valor
            salvar_lista_em_arquivo(lista, tipo)
            print(f"{tipo} editado com sucesso.")
            return

    print(f"{tipo} não encontrado.")



def excluir_item(lista, tipo):
    print(f"----{tipo}----Excluir")

    if tipo == "Matricula":
        try:
            codigo_turma = int(input("Informe o código da turma: "))
            codigo_estudante = int(input("Informe o código do estudante: "))
        except:
            print("Valor inválido")
            return

        for item in lista:
            if item["codigo_turma"] == codigo_turma and item["codigo_estudante"] == codigo_estudante:
                print("Matrícula encontrada:", item)
                lista.remove(item)
                salvar_lista_em_arquivo(lista, tipo)
                print(f"{tipo} excluído(a) com sucesso.")
                return

        print(f"{tipo} não encontrado(a).")
        return

    try:
        codigo = int(input("Informe o código do item que deseja excluir: "))
    except:
        print("Valor inválido")
        return

    for item in lista:
        if item["codigo"] == codigo:
            print(item)
            lista.remove(item)
            salvar_lista_em_arquivo(lista, tipo)
            print(f"{tipo} excluído(a) com sucesso.")
            return

    print(f"{tipo} não encontrado(a).")



#exibição do menu de operações - submenu
def exibir_menu_itens(tipo):
    print(f"\n----{tipo} - Menu de Operações----")
    print("1 - Incluir")
    print("2 - Listar")
    print("3 - Editar")
    print("4 - Excluir")
    print("5 - Voltar ao Menu Principal")
    return int(input("Digite a opção desejada: "))


#gerenciamento das operações
def gerenciar_itens(tipo):
    lista = carregar_lista_do_arquivo(tipo)
    try:
        while True:
            opcao = exibir_menu_itens(tipo)
            if opcao == 1:
                incluir_item(lista, tipo)
            elif opcao == 2:
                listar_itens(lista, tipo)
            elif opcao == 3:
                editar_item(lista, tipo)
            elif opcao == 4:
                excluir_item(lista, tipo)
            elif opcao == 5:
                break
            else:
                print("Opção inválida. Tente novamente.")
        return
    except:
        print("valor inválido")
        return


# Menu principal
def exibir_menu_principal():
    print("\n----Menu Principal----")
    print("1 - Estudante")
    print("2 - Professor")
    print("3 - Disciplina")
    print("4 - Turma")
    print("5 - Matrícula")
    print("6 - Sair")
    return int(input("Digite a opção desejada: "))


#progarama principal
def funcao_principal():
    while True:
        try:
            opcao = exibir_menu_principal()
            if opcao == 1:
                gerenciar_itens("Estudante")
            elif opcao == 2:
                gerenciar_itens("Professor")
            elif opcao == 3:
                gerenciar_itens("Disciplina")
            elif opcao == 4:
                gerenciar_itens("Turma")
            elif opcao == 5:
                gerenciar_itens("Matricula")
            elif opcao == 6:
                print("Encerrando o programa. Até mais..")
                break
            else:
                print("Opção inválida. Tente novamente")
        except:
            print("Opção inválida. Tente de novo")

if __name__ == "__main__": #O motivo dessa linha, é para não ter problemas em caso de importação desse código.
    funcao_principal()
