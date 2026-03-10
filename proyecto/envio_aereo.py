class envio_aereo:
    def __init__(self, impuesto_envio_aereo: float , tarifa_envio : float):
        self.impuesto_envio_aereo = impuesto_envio_aereo
        self.tarifa_envio = tarifa_envio

    def calcular_impuesto_envio_aereo(self): 
        costo_base = self.calcular_costo_envio_aereo
        total = costo_base + self.costo_envio
       
