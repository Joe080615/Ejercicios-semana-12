## Edad del usuario

edad = int(input("Ingrese su edad: "))
if edad < 18:
    print("Eres menor de edad.")
elif edad < 60:
    print("Eres mayor de edad.")
else:
    print("Eres un adulto mayor.")
