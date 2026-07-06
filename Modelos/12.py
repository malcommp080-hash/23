from pydoc import source_synopsis
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score

class ModeloPrediccionEnergia:
    def __init__(self, n_estimadores=100, max_profundidad=None, random_state=42):
        """
        Inicializa el modelo configurando los hiperparámetros críticos del bosque.
        """
        self.modelo = RandomForestRegressor(
            n_estimators=n_estimadores,
            max_depth=max_profundidad,
            oob_score=True,
            random_state=random_state,
            n_jobs=-1 
        )
        self.X_train = None
        self.X_test = None
        self.y_train = None
        self.y_test = None

    def generar_datos_simulados(self, n_muestras=500):
        """
        Genera un dataset sintético para simular el consumo eléctrico de hogares
        basado en variables predictoras (características).
        """
        np.random.seed(42)
        
        habitantes = np.random.randint(1, 6, size=n_muestras)
        dispositivos = np.random.randint(3, 15, size=n_muestras)
        autos_electricos = np.random.randint(0, 3, size=n_muestras)
        cargadores = np.random.randint(0, 2, size=n_muestras)
        
        X = pd.DataFrame({
            'habitantes': habitantes,
            'dispositivos': dispositivos,
            'autos_electricos': autos_electricos,
            'cargadores': cargadores
        })
        
        y = (habitantes * 120) + (dispositivos * 25) + (autos_electricos * 350) + (cargadores * 80) \
            + np.random.normal(0, 40, size=n_muestras)
            
        return X, y

    def preparar_datos(self, X, y, test_size=0.2):
        """
        Divide el conjunto de datos en entrenamiento y prueba.
        """
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            X, y, test_size=test_size, random_state=42
        )

    def entrenar(self):
        """
        Entrena el bosque aleatorio aplicando Bootstrapping y selección aleatoria de nodos.
        """
        if self.X_train is source_synopsis or self.y_train is None:
            raise ValueError("Primero debes preparar los datos con preparar_datos().")
        self.modelo.fit(self.X_train, self.y_train) 

    def evaluar(self):
        """
        Calcula las métricas de rendimiento teóricas y el error de generalización.
        """
        predicciones = self.modelo.predict(self.X_test)
        
        mse = mean_squared_error(self.y_test, predicciones)
        r2 = r2_score(self.y_test, predicciones)
        
        oob_score = self.modelo.oob_score_
        
        print("=== EVALUACIÓN DEL MODELO ===")
        print(f"Error Cuadrático Medio (MSE): {mse:.2f}")
        print(f"Coeficiente de Determinación ($R^2$): {r2:.4f}")
        print(f"Métrica interna OOB Score: {oob_score:.4f}")
        print("-" * 30)

    def mostrar_importancia_caracteristicas(self, nombres_columnas):
        """
        Muestra matemáticamente cuáles variables aportaron más a la reducción de impureza.
        """
        importancias = self.modelo.feature_importances_
        df_importancia = pd.DataFrame({
            'Característica': nombres_columnas,
            'Importancia (MDI)': importancias
        }).sort_values(by='Importancia (MDI)', ascending=False)
        
        print("\n=== IMPORTANCIA DE LAS VARIABLES ===")
        print(df_importancia.to_string(index=False))

if __name__ == "__main__":
    # 1. Instanciar la clase del modelo (Configuramos un bosque de 150 árboles)
    pipeline = ModeloPrediccionEnergia(n_estimadores=150, random_state=42)
    
    # 2. Generar y estructurar datos
    X, y = pipeline.generar_datos_simulados(n_muestras=600)
    pipeline.preparar_datos(X, y, test_size=0.2)
    
    # 3. Ajustar el Bosque Aleatorio
    pipeline.entrenar()
    
    # 4. Validar resultados generales y el OOB Error
    pipeline.evaluar()
    
    # 5. Analizar qué variables controlan el peso del modelo
    pipeline.mostrar_importancia_caracteristicas(X.columns)