poder = input("Qual é o seu poder favorito? (Voar, Força, Invisibilidade): ")

if poder.lower() == "voar":
    print("Você pode voar pelos céus! ✈️")
elif poder.lower() == "força":
    print("Você tem força sobre-humana! 💪")
elif poder.lower() == "invisibilidade":
    print("Você pode ficar invisível quando quiser! 👻")
else:
    print("Esse poder não existe! Escolha entre Voar, Força ou Invisibilidade.")
