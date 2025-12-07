class CuentaBancaria:
    def __init__(self, numero_cuenta, nombre_cliente, fecha_apertura, balance=0.0):
        self.numero_cuenta = numero_cuenta
        self.nombre_cliente = nombre_cliente
        self.fecha_apertura = fecha_apertura
        self.balance = balance

    def pago(self, monto):
        if 0 < monto <= self.balance:
            self.balance -= monto
            print(f"pago realizado: {monto:.2f}, Balance actual: {self.balance:.2f}")
        else:
            print(f"saldo insuficiente o monto invalido")
    
    def retiro(self, monto):
        if 0 < monto <= self.balance:
            self.balance -= monto
            print(f"Retiro exitoso: {monto:.2f} Balance actual: {self.balance:.2f}")
        else:
            print("Fondos insuficientes o monto invalido.")

    def mostrar_balance(self):
        print("Balance disponible:", self.balance)

# EJEMPLO DE USO
cuenta1 = CuentaBancaria("987654321", "Luisa Rodriguez", "03-12-2025", 1500.0)

while True:
    print("\n--- MENU DE CUENTA BANCARIA ---")
    print("1. Mostrar balance")
    print("2. Realizar pago")
    print("3. Retirar dinero")
    print("4. Salir")
    
    opcion = input("Seleccione una opcion: ")

    if opcion == "1":
        cuenta1.mostrar_balance()
    elif opcion == "2":
        monto = float(input("Ingresa el monto del pago: "))
        cuenta1.pago(monto)
    elif opcion == "3":
        monto = float(input("Ingrese el monto a retirar:"))
        cuenta1.retiro(monto)
    elif opcion == "4":
        print(" Saliendo de sistema")
        break
    else:
        print("Opcion invalida, intente de nuevo.")