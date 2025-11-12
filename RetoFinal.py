def asignarBilletes(cantidad):
    billetes = [50000,20000,10000,5000,2000,1000]
    cantidadesBilletes = {}
    for e in billetes:
        cantidadBilletes = cantidad//e
        cantidadesBilletes[e] = cantidadBilletes
        cantidad -= cantidadBilletes*e
    for b in billetes:
        print(f"{cantidadesBilletes[b]} Billetes de {b}")
              
def pedirMonto():
    while True:
        try:
            cantidad = int(input("Digite la cantidad de dinero a retirar: "))
            if cantidad>=1000 and cantidad%1000 == 0:
                asignarBilletes(cantidad)
                break
            else:
                print("La cantidad debe ser mayor o igual a 1000 y multiplo de 1000")
        except Exception as e:
            print("Digite un valor numerico entero")


def main():
    pedirMonto()
    
if __name__ == "__main__":
    main()
