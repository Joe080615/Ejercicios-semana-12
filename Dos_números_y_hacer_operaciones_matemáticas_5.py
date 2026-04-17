## Dos números y hacer operaciones matemáticas

num1 = float(input("Ingrese el primer número: "))
num2 = float(input("Ingrese el segundo número: "))
operacion = input("Ingrese la operación (+, -, *, /): ")

if operacion == "+":
    resultado = num1 + num2
    print("El resultado de la suma es:", resultado)
elif operacion == "-":
    resultado = num1 - num2
    print("El resultado de la resta es:", resultado)
elif operacion == "*":
    resultado = num1 * num2
    print("El resultado de la multiplicación es:", resultado)
elif operacion == "/":
    if num2 != 0:
        resultado = num1 / num2
        print("El resultado de la división es:", resultado)
    else:
        print("Error: No se puede dividir por cero.")
else:
    print("Operación no válida.")
