def display_canciones():
    print("\n___listado principal___")
    print("1. crear archivo bts.txt")
    print("2. escribir datos en bts.txt")
    print("3. leer archivo bts.txt")

    print("0. salir")
def main():
    while True:
        display_canciones()
        choice = input("seleccione una opcion: ")
        if choice=="1":
            with open("bts.txt" ,"w") as file:
                file.write("listado creado exitosamente" + '\n')
                print("listado bts.txt creado")
        elif choice =="2":
            with open("bts.txt","a")as file:
                a = input("escriba alguna cancion: ")    
                file.write(a+"\n")
            print("informacion agregada al listado")
        elif choice =="3":
            with open ("bts.txt","r") as file:
                content=file.read()
                print(content)
        elif choice =="0":
            print("saliendo de mi zona de confort")
            break
        else:
            print("opcion no valida intentelo de nuevo")


if __name__=="__main__":
    main()       