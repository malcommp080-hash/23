import pandas as pd
from sklearn.linear_model import LinearRegression

class regresionLineal:
    def __init__(self, datos):
        self.df = pd.DataFrame(datos)
        self.modelo = LinearRegression()

    def entrenar_modelo(self):
        x = self.df[
            [
                "habitantes",
                "dispositivos",
                "autos",
                "cargadores"
            ]
        ]
        y = self.df["consumo"]
        self.modelo.fit(x, y)

    def predecir_consumo(self, nueva_vivienda):
        prediccion = self.modelo.predict(nueva_vivienda)
        return round(prediccion[0], 2)


if __name__ == "__main__":
   
    datos = {
        "habitantes": [2,3,4,4,5,5,6,6,7,8],
        "dispositivos": [2,3,4,5,6,7,8,8,10,12],
        "autos": [0,0,1,1,1,2,2,2,2,3],
        "cargadores": [0,0,1,1,1,2,2,2,2,3],
        "consumo":[140,165,210,225,260,320,360,380,430,510]
    }

    modelo = regresionLineal(datos)
    modelo.entrenar_modelo()

    nueva_vivienda = [[5,8,2,2]]
    consumo_estimado = modelo.predecir_consumo(nueva_vivienda)
    print(" Consumo estimado:", consumo_estimado, "kWh")
