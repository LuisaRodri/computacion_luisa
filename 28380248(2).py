def restaurante():
    print("\n___lista comida___")
    print("1. crear archivo restaurante.txt")
    print("2. agregar pedido a restaurante.txt")
    print("3. leer  restaurante.txt")   
    print("4. metodo de pago")

    print("0. salir")

def pago():
    print("1. Pago en efectivo")
    print("2. Pago tarjeta")
    b = input("Seleccione metodo de pago:")
    if b == "1":
        print("cancele en caja")
    if b == "2":
        int(input("introduzca el numero de tarjeta"))
        int(input("introduzca clave"))

def main():
    while True:
        restaurante()
        choice = input("seleccione una opcion: ")

        if choice=="1":
            with open("restaurante.txt" ,"w") as file:
                file.write("archivo de compra creado exitosamente" + '\n')
                print("archivo restaurante creado")

        elif choice =="2":
            with open("restaurante.txt","a")as file:
                a = input("escriba orden : ")    
                file.write(a+"\n")
            print("orden agregada al listado")

        elif choice =="3":
            with open ("restaurante.txt","r") as file:
                content=file.read()
                print(content)

        elif choice =="0":
            print("saliendo...")
            break
        else:
            print("opcion invalida")


if __name__=="__main__":
    main()       