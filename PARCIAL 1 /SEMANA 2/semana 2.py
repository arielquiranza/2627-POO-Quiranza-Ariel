"""
Asignatura: Programación Orientada a Objetos - Semana 2
Tema: Clases, atributos, métodos y creación de objetos en Python.
"""
class CuentaBancaria:
    """Representa una cuenta bancaria del mundo real."""

    def __init__(self, titular: str, numero_cuenta: str, saldo: float = 0.0) -> None:
        # Atributos de instancia (3 atributos principales)
        self.titular = titular
        self.numero_cuenta = numero_cuenta
        self.saldo = saldo

    def depositar(self, monto: float) -> None:
        """Agrega un monto positivo al saldo de la cuenta."""
        if monto <= 0:
            print("Error: El monto a depositar debe ser mayor que cero.")
            return
        self.saldo += monto
        print(f"Depósito de ${monto:.2f} realizado en la cuenta {self.numero_cuenta}.")

    def retirar(self, monto: float) -> None:
        """Retira un monto de la cuenta si hay saldo suficiente."""
        if monto <= 0:
            print("Error: El monto a retirar debe ser mayor que cero.")
            return
        if monto > self.saldo:
            print(
                f"Fondos insuficientes en {self.numero_cuenta}. "
                f"Saldo disponible: ${self.saldo:.2f}"
            )
            return
        self.saldo -= monto
        print(f"Retiro de ${monto:.2f} realizado en la cuenta {self.numero_cuenta}.")

    def mostrar_resumen(self) -> None:
        """Muestra la información actual de la cuenta bancaria."""
        print(
            f"Titular: {self.titular} | Cuenta: {self.numero_cuenta} | "
            f"Saldo actual: ${self.saldo:.2f}"
        )


def main() -> None:
    print("=== DEMOSTRACIÓN DE CLASE Y OBJETOS: CUENTA BANCARIA ===\n")

    # Creación de al menos dos objetos diferentes
    cuenta_principal = CuentaBancaria("Ariel Quiranza", "001-984512-0", 150.00)
    cuenta_respaldo = CuentaBancaria("María López", "001-773219-4", 300.00)

    # Uso del primer objeto
    cuenta_principal.mostrar_resumen()
    cuenta_principal.depositar(75.50)
    cuenta_principal.retirar(40.00)
    cuenta_principal.mostrar_resumen()
    print("-" * 55)

    # Uso del segundo objeto
    cuenta_respaldo.mostrar_resumen()
    cuenta_respaldo.retirar(120.00)
    cuenta_respaldo.depositar(50.00)
    cuenta_respaldo.mostrar_resumen()


if __name__ == "__main__":
    main()