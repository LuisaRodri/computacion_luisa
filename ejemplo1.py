listas=["manuel","maria","francisco"]
pregunta = input ("ingrese nombre:")
encontrado = False

for lista in listas: 
    print(lista)
    if lista == "manuel":
        print("bienvenido , manuel")

        if lista == pregunta: 
            print(f"bienvenido,{pregunta}")
            encontrado = True

            if not encontrado:
                print(f"{pregunta} no esta en la lista")

