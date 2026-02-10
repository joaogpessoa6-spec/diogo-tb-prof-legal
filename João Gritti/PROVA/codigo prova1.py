import os


while True:
    os.system("cls"if os.name=="nt"else"clear")
    while True:
        nome=input("Olá, Digite seu nome:")
        if all(char.isalpha() or char.iss()for char in nome) and nome.strip():
            nome=nome.strip()
            break
        else:
            print("Nome inválido. Por favor, digite apenas letras e espaços.")
            print(f"\nQue legal{nome} que voce está usando nosso programa.")
            while True:
                while True:
                    try:
                        numero_tabuada=(input("\nDigite um Numero para ver a sua tabuada:"))
                        os.system("cls" if os.name == "nt"else"clear")
                        print("-"*20)
                        print(f" Tabuada do {numero_tabuada}")
                        print("-"*20)
                        for multiplicador in range(1,11):
                            resultado=numero_tabuada*multiplicador
                            print(f"{numero_tabuada}x{multiplicador:2d}={resultado}")
                            print("-"*20)
                            break
                    except ValueError:
                        print("Erro: Voce não digitou um numero valido. Por favor, tente novamente.")
                        while True:
                            break
                        else:
                         continuar = input("\nDeseja continuar (s\n)?").lower()
                        print("Ooção invalida, digite 's' para sim ou 'n' para não.")
                        if continuar in ('s','n'):
                       if continuar=='n':
                                print("Obrigado por usar o programa! Até mais.")
                                exit()
        