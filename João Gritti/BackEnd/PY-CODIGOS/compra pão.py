# 1. Criando a lista inicial de tarefas
tarefas = ["Comprar Pão", "Estudar Python", "Pagar Contas"]

# 2. Inserindo a tarefa urgente no índice 0 (início da lista)
tarefas.insert(0, "Responder Email Urgente")

# 3. Removendo a tarefa "Estudar Python" da lista
tarefas.remove("Estudar Python")

# 4. Removendo o último item da lista e guardando ele para mostrar depois
item_descartado = tarefas.pop()

# Imprimindo o item que foi descartado
print("Item descartado:", item_descartado)

# 5. Imprimindo a lista final de tarefas
print("Lista final de tarefas:", tarefas)
