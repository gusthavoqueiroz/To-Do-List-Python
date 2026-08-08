import json
# transformar estruturas Python em JSON para salvar;
# transformar JSON de volta em estruturas Python para carregar.

# dict


def carregar_tarefas():
     with open("tarefas.json", "r") as arquivo:
          return json.load(arquivo)


def salvar_tarefas():
    with open("tarefas.json", "w") as arquivo:
         json.dump(tarefas, arquivo)


tarefas = carregar_tarefas()
opc = 0


def mostrar_tarefas():
        for index, tarefa in enumerate(tarefas, start=1):
            if tarefa["concluida"]:
                print(f'{index}. [x] {tarefa["nome"]}')
            else:
                print(f'{index}. [ ] {tarefa["nome"]}')
        print()


def adicionar_tarefa():
    tarefa = input('Digite a tarefa: ')

    tarefa = tarefa.strip()
    if not tarefa:
        print("Tarefa Inválida")
        return
    
    nova_tarefa = {
        "nome": tarefa,
        "concluida": False
    }
    
    tarefas.append(nova_tarefa)
    salvar_tarefas()
     

def remover_tarefa():
        if not tarefas:
            print("Não há tarefas")
            return

        mostrar_tarefas()

        remover = input("Digite o número de qual gostaria de remover: ")

        try:
            remover = int(remover)
        
        except ValueError: 
            print("Digite um número válido")
            return


        total_tarefas = len(tarefas)
        if total_tarefas < remover or remover < 1:
            print('Tarefa Inválida')
            return

        escolha = tarefas[remover-1]
        del tarefas[remover-1]

        print(f'A tarefa removida foi ({escolha["nome"]})')

        salvar_tarefas()


def concluir_tarefa():
    if not tarefas:
                print("Não há tarefas")
                return

    mostrar_tarefas()
     
    tarefa_concluir = input('Digite o número da tarefa que você quer marcar como concluída: ')

    try:
        tarefa_concluir = int(tarefa_concluir)
            
    except ValueError: 
        print("Digite um número válido")
        return
    
     
    total_tarefas = len(tarefas)
    if total_tarefas < tarefa_concluir or tarefa_concluir < 1:
        print('Tarefa Inválida')
        return
     
    indice = tarefa_concluir-1
    tarefas[indice]["concluida"] = True

    salvar_tarefas()






while opc != 5:
    print()
    print('===========')
    print('1 - Mostrar tarefas')
    print('2 - Adicionar tarefa')
    print('3 - Marcar tarefas como concluída')
    print('4 - Remover tarefas')
    print('5 - Sair')

    opc = (input('Digite sua opção: '))
    print()

    try:
        opc = int(opc)

    except ValueError: 
        print("Digite um número válido")
        continue

    if opc == 1:
        print('TAREFAS:')
        mostrar_tarefas()

    elif opc == 2:
        adicionar_tarefa()
        
    elif opc == 3:
        concluir_tarefa()

    elif opc == 4:
        print("LISTA: ")
        remover_tarefa()

    elif opc == 5:
        print("Saindo...")

    else:
        print("Opção Inválida")
