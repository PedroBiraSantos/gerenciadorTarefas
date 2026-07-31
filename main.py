import json
from datetime import datetime

def mostrar_menu():
    print("""=== Gerenciador de tarefas ===

1 - Adicionar tarefa
2 - Ver tarefas
3 - Apagar tarefa
4 - Marcar tarefa como concluída
7 - Sair
""")

def salvar_tarefas(tarefas):
    with open("tarefas.json", "w", encoding="utf-8") as arquivo:
        json.dump(tarefas, arquivo, indent=4, ensure_ascii=False)

def carregar_tarefas():
    try:
        with open("tarefas.json", "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)

    except (FileNotFoundError, json.JSONDecodeError):
        return []

tarefas = carregar_tarefas()

rodando = True

while rodando:
    mostrar_menu()
    opcao = int(input("Escolha uma opcao: "))

    if opcao == 1:
        nome = input("Digite o nome da tarefa: ")

        while True:
            try:
                status = int(input("Digite 1 caso concluída ou 2 caso pendente: "))
            except ValueError:
                print("Digite um número válido.")
                continue

            if status == 1 or status == 2:
                break
            else:
                print("Digite apenas 1 ou 2.")

        while True:
            data = input("Data (DD/MM/AAAA): ")

            try:
                data = datetime.strptime(data, "%d/%m/%Y")
                data = data.strftime("%d/%m/%Y")
                break
            except ValueError:
                print("Data inválida. Use o formato DD/MM/AAAA.")

        if status == 1:
            status = "Concluída"
        else:
            status = "Pendente"

        tarefa = {
            "nome": nome,
            "status": status,
            "data": data
        }

        tarefas.append(tarefa)

        salvar_tarefas(tarefas)

    elif opcao == 2:
        for tarefa in tarefas:
            print(f"Nome: {tarefa['nome']}, Status: {tarefa['status']}, Data: {tarefa['data']}")

    elif opcao == 3:
        nome_tarefa = input("Digite o nome da tarefa que deseja apagar: ")
        tarefas = [tarefa for tarefa in tarefas if tarefa['nome'] != nome_tarefa]
        salvar_tarefas(tarefas)
        print(f"Tarefa '{nome_tarefa}' apagada com sucesso.")

    elif opcao == 4:
        nome_tarefa = input("Digite o nome da tarefa que deseja marcar como concluída: ")
        for tarefa in tarefas:
            if tarefa['nome'] == nome_tarefa:
                tarefa['status'] = "Concluída"
                salvar_tarefas(tarefas)
                print(f"Tarefa '{nome_tarefa}' marcada como concluída.")
                break
        else:
            print(f"Tarefa '{nome_tarefa}' não encontrada.")

    elif opcao == 7:
        rodando = False
        print("Programa encerrado")