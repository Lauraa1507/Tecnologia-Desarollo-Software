import math

class Figura:
    def __init__(self, posicionX, posicionY):
        self.posicionX = posicionX
        self.posicionY = posicionY

    def calcular_area(self):
        raise NotImplementedError("Este método debe ser implementado en la subclase")

    def calcular_perimetro(self):
        raise NotImplementedError("Este método debe ser implementado en la subclase")

class Circulo(Figura):
    def __init__(self, posicionX, posicionY, radio):
        super().__init__(posicionX, posicionY)
        self.radio = radio

    def calcular_area(self):
        return math.pi * self.radio ** 2

    def calcular_perimetro(self):
        return 2 * math.pi * self.radio

class Rectangulo(Figura):
    def __init__(self, posicionX, posicionY, base, altura):
        super().__init__(posicionX, posicionY)
        self.base = base
        self.altura = altura

    def calcular_area(self):
        return self.base * self.altura

    def calcular_perimetro(self):
        return 2 * (self.base + self.altura)

class Triangulo(Figura):
    def __init__(self, posicionX, posicionY, lado1, lado2, lado3, base, altura):
        super().__init__(posicionX, posicionY)
        self.lado1 = lado1
        self.lado2 = lado2
        self.lado3 = lado3
        self.base = base
        self.altura = altura

    def calcular_area(self):
        return (self.base * self.altura) / 2

    def calcular_perimetro(self):
        return self.lado1 + self.lado2 + self.lado3

def menu():
    while True:
        print("\n=== MENÚ DE FIGURAS GEOMÉTRICAS ===")
        print("1. Círculo")
        print("2. Rectángulo")
        print("3. Triángulo")
        print("4. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            x = float(input("Ingrese la posición X: "))
            y = float(input("Ingrese la posición Y: "))
            radio = float(input("Ingrese el radio: "))
            figura = Circulo(x, y, radio)

        elif opcion == "2":
            x = float(input("Ingrese la posición X: "))
            y = float(input("Ingrese la posición Y: "))
            base = float(input("Ingrese la base: "))
            altura = float(input("Ingrese la altura: "))
            figura = Rectangulo(x, y, base, altura)

        elif opcion == "3":
            x = float(input("Ingrese la posición X: "))
            y = float(input("Ingrese la posición Y: "))
            lado1 = float(input("Ingrese lado 1: "))
            lado2 = float(input("Ingrese lado 2: "))
            lado3 = float(input("Ingrese lado 3: "))
            base = float(input("Ingrese la base: "))
            altura = float(input("Ingrese la altura: "))
            figura = Triangulo(x, y, lado1, lado2, lado3, base, altura)

        elif opcion == "4":
            print("Saliendo del programa...")
            break

        else:
            print("Opción inválida, intente de nuevo.")
            continue

        print(f"\nÁrea: {figura.calcular_area():.2f}")
        print(f"Perímetro: {figura.calcular_perimetro():.2f}")

if __name__ == "__main__":
    menu()