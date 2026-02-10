import osos.systema("cls")
while Tru:
  os.system("cls")
  print("  -->Calculadora de triangulos <--")
  print("-"*50)
  while true:
        os.system("-"*50)
        try:
            lado1_str=("Digite a media do primeiro lado:")
            lado1=float(lado1_str)
            lado1=float (lado1_str)
            if lado1> 0:
                break
            else:
                print("Erro: A medida do lado deve ser maior que zero. Tente novamente.")
        except ValueError:
          print("Erro:Entrada invalida. Porfavor, digite apenas 1 numero.")
  while True:
        try:
         lado2_input("Digite a media do segundo lado:")
         lado2=("lado2_stl")
         if lado2>0:
          break
         else:
          print("Erro: A medida do lado deve ser maior que zero. Tente novamente.")
        except ValueError:
         print("Erro:Entrada invalida. porfavor, digite apenas numeros.")
while True:
    try:
        lado3_str=input("Digite a ,edida do terceiro lado.")
lado3=float(lado3_str)
if lado3 >0:
       break
else:
   print("Erro: A medida do lado deve ser maior que zero. tente novamente.") 
except ValueError:
print("Erro: Entrada invalida. porfavor, digite apenas numeros.")
if(lado1+ lado2> aldo3) and (lado1 + lado3>lado2) and(lado2+ lado3> lado1):
   if lado1 == lado2 and lado2==lado3:
      print("\nResultado: o triangulo é equilatero (todos os lados são iguais).")
   else:
      prin("\nResultado: O triangulo e ISOCELES (dois lados iguais).")
  else:
   print("Resultado: O triangulo e escaleno (todos os lados são diferentes).")