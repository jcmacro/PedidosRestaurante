#Juan Carlos Macias

class Restaurante:
    def __init__(self):
        # Lista para guardar pedidos activos
        self.pedidos = []

    def agregar_pedido(self, mesa, platos, total):
        pedido = {"mesa": mesa, "platos": platos, "total": total}
        self.pedidos.append(pedido)
        print(f"Pedido agregado: Mesa {mesa}, Total ${total}")

    def entregar_pedido(self, mesa):
        # Buscar pedido por mesa y eliminarlo
        for pedido in self.pedidos:
            if pedido["mesa"] == mesa:
                self.pedidos.remove(pedido)
                print(f"Pedido de la mesa {mesa} entregado y eliminado.")
                return
        print(f"No se encontró pedido para la mesa {mesa}.")

    def mostrar_pedidos(self):
        if not self.pedidos:
            print("No hay pedidos pendientes.")
        else:
            print("\n Pedidos pendientes:")
            for pedido in self.pedidos:
                print(f"- Mesa {pedido['mesa']}: {pedido['platos']} | Total: ${pedido['total']}")


# Programa principal con menú interactivo
def main():
    restaurante = Restaurante()

    while True:
        print("\n--- Sistema de Pedidos ---")
        print("1. Agregar pedido")
        print("2. Entregar pedido")
        print("3. Mostrar pedidos pendientes")
        print("4. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            mesa = input("Ingrese número de mesa: ")
            platos = input("Ingrese los platos (separados por comas): ")
            total = float(input("Ingrese el total a pagar: "))
            restaurante.agregar_pedido(mesa, platos, total)
        elif opcion == "2":
            mesa = input("Ingrese número de mesa a entregar: ")
            restaurante.entregar_pedido(mesa)
        elif opcion == "3":
            restaurante.mostrar_pedidos()
        elif opcion == "4":
            print("Saliendo del sistema, gracias por visitarnos...")
            break
        else:
            print("Opción no válida, intentelo de nuevo.")


if __name__ == "__main__":
    main()
