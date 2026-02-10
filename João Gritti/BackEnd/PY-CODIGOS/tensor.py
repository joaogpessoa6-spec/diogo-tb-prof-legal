import torch
import torch.nn as nn
import torch.optim as optim

x=torch.tensor([[1,0],[2,0],[3,0],[4,0]])
y=torch.tensor([[3,0],[5,0],[7,0],[9,0]])
modelo=nn.Linear(in_features=1,out_features=1)
criterio=nn.MSELoss()
otimizador=optim.SGD(modelo.parameters(),lr=0.01)
for epoca in range(500):
    y_pred=modelo(x)      #Zerar gradientes acumulados
    perda=criterio(y_pred,y)  #Backward: calculadora gradientes
    otimizador.zero_grad() #Atualizar pesos
    perda.backward()
    otimizador.step()
    if epoca % 50 == 0:
        print(f"Epoca {epoca+1},perda: {perda.item():.4f}")
        entrada=torch.tensor([[5.0]])
        saida=modelo(entrada)
        print(f"Previsao para x=5: {saida.item():.2f}")