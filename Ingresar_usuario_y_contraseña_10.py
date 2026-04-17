## Ingresar usuario y contraseña

usuario = input("Ingrese su nombre de usuario: ")
contraseña = input("Ingrese su contraseña: ")
if usuario == "admin" and contraseña == "1234":
    print("Inicio de sesión exitoso.")
else:
    print("Nombre de usuario o contraseña incorrectos.")
