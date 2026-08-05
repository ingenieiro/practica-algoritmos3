edad=int(input("POR FAVOR INGRESE LA EDAD DEL CLIENTE "))
permitido=True
if edad>=18:
    permitido=True
else:
    permitido=False
if permitido:
    print("PODES INGRESAR")
else:
    print("NO PODES INGRESAR")
