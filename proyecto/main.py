from entidades.envio_terrestre import Envioterrestre

et = Envioterrestre("Juanito Hernandez",
                    "Calle 10 colonia centro, Guaymas sonora",
                    12.5,
                    1393,
                    1490)


total = et.calcular_costo()
print(total)

