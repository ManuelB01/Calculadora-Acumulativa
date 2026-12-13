# Funciones
def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        raise ValueError("No se puede dividir entre cero.")
    return a / b

def potenciar(a, b):
    if a == 0 and b < 0:
        raise ZeroDivisionError("No se puede calcular la potencia de cero con un exponente negativo.")
    if a < 0 and b % 1 != 0:
        raise ValueError("No se puede calcular una potencia real de una base negativa con un exponente fraccionario.")
    return a ** b

def raiz_cuadrada(a):
    if a < 0:
        raise ValueError("No se puede calcular la raíz cuadrada de un número negativo.")
    return a ** 0.5

def es_finito(number):
    return not (number == float('inf') or number == float('-inf') or number != number)

def main():
    print("¡Bienvenido! Esta es una calculadora que permite realizar operaciones acumulativas :D")
    print("Puedes elegir una operación distinta en cada paso y el resultado se acumulará.")
    print("Si en algún momento deseas terminar, simplemente escribe 'terminar' o 'fin'.")

    while True:
        while True:
            try:
                resultado = float(input("Ingresa el primer número: "))
                if not es_finito(resultado):
                    print("Infinitos y NaN no son válidos.")
                    continue
                break
            except ValueError:
                print("Eso no parece un número. Inténtalo de nuevo.")

        while True:
            operacion = input("\nElige la siguiente operación: suma, resta, multiplicación, división, "
                "potenciación o raíz cuadrada (o escribe 'terminar' o 'fin'):").strip().lower()
            if operacion in ("terminar", "fin"):
                break
            if operacion not in ("suma", "resta", "multiplicación", "multiplicacion", "división", "division",
                "potenciación", "potenciacion", "potenciar", "raíz cuadrada", "raiz cuadrada"):
                print("Operación no válida.")
                continue

            es_raiz = operacion in ("raíz cuadrada", "raiz cuadrada")
            if not es_raiz:
                while True:
                    try:
                        numero = float(input("Ingresa el siguiente número: "))
                        if not es_finito(numero):
                            print("Infinitos y NaN no son válidos.")
                            continue
                        break
                    except ValueError:
                        print("No se puede convertir a número. Inténtalo de nuevo.")
            resultado_anterior = resultado
            try:
                if operacion == "suma":
                    resultado = sumar(resultado, numero)
                elif operacion == "resta":
                    resultado = restar(resultado, numero)
                elif operacion in ("multiplicación", "multiplicacion"):
                    resultado = multiplicar(resultado, numero)
                elif operacion in ("división", "division"):
                    resultado = dividir(resultado, numero)
                elif operacion in ("potenciación", "potenciacion", "potenciar"):
                    resultado = potenciar(resultado, numero)
                elif es_raiz:
                    resultado = raiz_cuadrada(resultado)
            except (ValueError, ZeroDivisionError) as error:
                print(error)
                continue
            except OverflowError:
                print("No se puede calcular la potencia con los valores indicados. Inténtalo de nuevo.")
                continue
            if resultado == -0.0:
                resultado = 0.0
            if not es_finito(resultado):
                print("El resultado no es finito. Se conserva el resultado anterior.")
                resultado = resultado_anterior
                continue
            print(f"Resultado actual / acumulado: {resultado}")

        print("Resultado final:", resultado)
        continuar = input("¿Quieres empezar otro cálculo? (si/no): ").strip().lower()
        if continuar not in ("si", "sí"):
            break
    print("¡Gracias por usar la calculadora!")

if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nPrograma terminado")
    except Exception as e:
        print(f"Error inesperado: {e}")