## Descuento de compras

monto = float(input("Ingresa el monto de la compra: "))

if monto > 100:
    descuento = monto * 0.20
    monto_final = monto - descuento
    print("Descuento: $", descuento)
    print("Monto final a pagar: $", monto_final)
elif 50 <= monto <= 100:
    descuento = monto * 0.10
    monto_final = monto - descuento
    print("Descuento: $", descuento)
    print("Monto final a pagar: $", monto_final)
else:
    print("Sin descuento. Monto a pagar: $", monto)
