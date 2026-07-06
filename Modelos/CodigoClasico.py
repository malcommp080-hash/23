from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List, Dict, Any
import os
from xml.parsers.expat import model

import pandas as pd
from sklearn.tree import DecisionTreeClassifier, export_text


@dataclass(frozen=True)
class TransactionRequest:
    transaction_id: str
    monto_transaccion: float
    hora_del_dia: int
    intentos_fallidos_previos: int
    distancia_km: float
    antiguedad_cuenta_dias: int


@dataclass(frozen=True)
class FraudEvaluationResult:
    is_approved: bool
    score_fraudulento: float
    strategy_used: str


class DetectionStrategy(ABC):
    @abstractmethod
    def evaluate(self, transaction: TransactionRequest) -> FraudEvaluationResult:
        pass






classDesionTreeAIStrategy(DetectionStrategy):
    def __init__(self, datasher_path: str = "transsacciones_licitas.txt"):
        self.model = DecisionTreeClassifier(max_depth=5, random_state=42)
        self._features_names = ["monto", "hora", "intentos", "distancia", "antiguedad"]
        self._dataset_path = datasher_path
        self._ is_trained = False
        self._load_and_train_from_file()


def _load_and_train_from_file(self) -> None:
    print(f'[AI-Engine] Cargando registros históricos desde {self._dataset_path}...')
    
    if not os.path.exists(self._dataset_path):
        raise FileNotFoundError(f"No se encontró el archivo de datos en: {self._dataset_path}")
        
    # Leemos el archivo de texto de forma dinámica
    df = pd.read_csv(self._dataset_path, sep=",")
    
    X = df[self._features_names]
    y = df["es_fraude"]
    
    # El algoritmo calcula la entropía/Gini y corta los datos en un árbol
    self._model.fit(X, y)
    self._is_trained = True
    print(f"[AI-Engine] ¡Árbol de Decisión estructurado con éxito usando {len(df)} registros!")


print("\n --- REGALS LOGICAS AUTOGENERADAS POR EL ARBOL (IF/ELSE AUTOMATICOS)---")
reglas_texto = export_text(self._model, feature_names=self._features_names)
print(reglas_texto)
print("----------------------------------------------------------------")

def evaluate(self, transaction: TransactionRequest) -> FraudeEvaluationResult:
    """JUSTAMENTE ESTE METDO ES EL PURNTO CRITICO JPARA LA PREDICCION DEL FRAUDE"""
    features = [[
        transaction.monto_transaccion,
        transaction.hora_del_dia,
        transaction.intentos_fallidos_previos,
        transaction.distancia_km,
        transaction.antiguedad_cuenta_dias

    ]]


probabilidades = self._model.predict_proba(features)[0]


if len(self._model.classes_) ==1:

    clase_unica = self._model.classes_[0]

    probabilidad_fraude = probabilidaes[1]

# Si la única clase es '0' (lícito), la probabilidad de fraude '1' es 0.0
        probabilidad_fraude = 0.0 if clase_unica == 0 else 1.0
    else:
        # Si el modelo tiene ambas clases (0 y 1), extraemos el índice 1 normalmente
        probabilidad_fraude = probabilidades[1]

    # Si la probabilidad es mayor o igual al 50%, se considera fraude
    umbral_seguridad = 0.50
    aprobado = probabilidad_fraude < umbral_seguridad

 return FraudEvaluationResult(
        is_approved=aprobado,
        score_fraudulento=probabilidad_fraude,
        strategy_used="DecisionTreeAI (Single Tree - 5K Dataset)"
        
        )


class AntiFraudService:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super(AntiFraudService, cls).__new__(cls, *args, **kwargs)
        return cls._instance

    def __init__(self):
        if hasattr(self, '_initialicial'): return
        self._strategy: DetectionStrategy = None
        self._initialized = True

    def set_strategy(self, strategy: DetectionStrategy) -> None:
        print(f"\n[Gateway] Inyectando nueva estrategia: {strategy.__class__.__name__}")
        self._strategy = strategy

    def process_payment(self, transaction: TransactionRequest) -> FraudEvaluationResult:
        return self._strategy.evaluate(transaction)
    

    if__name__ == "__main__":
    gateway = AntiFraudService()

compra_entrante = TransactionRequest(
    transaction_id="TX-77411",
    monto_transaccion=12500.00,
    hora_del_dia=3,
    intentos_fallidos_previos=4,
    distancia_km=850.00,
    antiguedad_cuenta_dias=1
)

gateway.set_strategy(DecisionTreeAIStrategy(dataset_path="transacciones_licitas.txt"))

# Procesamos el pago
resultado = gateway.process_payment(compra_entrante)

print(f"\n[RESULTADO DE LA EVALUACIÓN]")
print(f"ID Transacción: {compra_entrante.transaction_id}")
print(f"Motor Utilizado: {resultado.strategy_used}")
print(f"Resultado Final: {'APROBADO' if resultado.is_approved else '¡RECHAZADO POR RIESGO DE FRAUDE!'}")
print(f"Score de Riesgo: {resultado.score_fraudulento * 100}%")


























































import pandas as pd
from sklearn.ensemble import RandomForestClassifier

FEATURE_NAMES = ["monto", "hora", "intentos", "distancia", "antiguedad"]

def crear_transaccion(tx_id: str, monto: float, hora: int, intentos: int, distancia: float, antiguedad: int) -> Dict[str, Any]:
    return {
        "transaccion_id": tx_id,
        "monto_transaccion": monto,
        "hora_del_dia": hora,
        "intentos_fallidos_previos": intentos,
        "distancia_km": distancia,
        "antiguedad_cuenta_dias": antiguedad
    }

def crear_resultado_evaluacion(is_approved: bool, score: float, estrategia: str) -> Dict[str, Any]:
    return {
        "is_approved": is_approved,
        "score_fraudulento": score,
        "strategy_used": estrategia
    }

def evaluar_legacy_ifelse(transaccion: Dict[str, Any]) -> Dict[str, Any]:
    monto = transaccion["monto_transaccion"]
    distancia = transaccion["distancia_km"]
    antiguedad = transaccion["antiguedad_cuenta_dias"]
    intentos = transaccion["intentos_fallidos_previos"]
    hora = transaccion["hora_del_dia"]

    if monto > 1000 and distancia > 700:
        if antiguedad < 2:
            return crear_resultado_evaluacion(is_approved=False, score=0.95, estrategia="Legacy-ifElse")
        
    if intentos > 3 and hora in [3,4]:
        return crear_resultado_evaluacion(is_approved=False, score=0.88, estrategia="Legacy-ifElse")
    
    return crear_resultado_evaluacion(is_approved=True, score=0.05, estrategia="Legacy-ifElse")

def inicializar_y_entrenar_ai() -> RandomForestClassifier:
    """Aquí es donde comienza el entrenamiento del modelo"""
    print("[AI-Random Forest] Generando dataset historico de entrenamiento desde Data warehouse...")
  
    # CORREGIDO: Se quitó el elemento extra en "hora" para que todos tengan longitud 10
    historial = {
        "monto": [150, 500, 1200, 300, 1500, 80, 4500, 20000, 600, 11000],
        "hora": [14, 18, 3, 22, 4, 15, 12, 15, 2, 9], 
        "intentos": [0, 0, 4, 0, 5, 0, 1, 4, 0, 5],
        "distancia": [5, 12, 850, 3, 1200, 8, 45, 900, 2, 950],
        "antiguedad": [365, 200, 1, 500, 0, 10, 180, 2, 30, 0],
        "es_fraude": [0, 0, 1, 0, 1, 0, 0, 1, 0, 1]
    }

    df = pd.DataFrame(historial)
    x = df[FEATURE_NAMES]
    y = df["es_fraude"]

    modelo = RandomForestClassifier(n_estimators=100, random_state=42)
    modelo.fit(x, y)

    print("[AI-Engine] ¡Bosque aleatorio entrenado exitosamente! 100 árboles listos ")
    return modelo

def evaluar_random_forest_ai(transaccion: Dict[str, Any], modelo: RandomForestClassifier) -> Dict[str, Any]:
    if modelo is None:
        raise ValueError("Error critico: El modelo de IA no ha sido entrenado o inicializado.")
    
    features_df = pd.DataFrame([{
        "monto": transaccion["monto_transaccion"],
        "hora": transaccion["hora_del_dia"],
        "intentos": transaccion["intentos_fallidos_previos"],
        "distancia": transaccion["distancia_km"],
        "antiguedad": transaccion["antiguedad_cuenta_dias"]
    }], columns=FEATURE_NAMES)

    probabilidad_fraude = modelo.predict_proba(features_df)[0][1]

    umbral_seguridad = 0.60
    aprobado = probabilidad_fraude < umbral_seguridad

    return crear_resultado_evaluacion(
        is_approved=aprobado, 
        score=probabilidad_fraude, 
        estrategia=f"RandomForestAI ({modelo.n_estimators} trees)"
    )

def procesar_pago(transaccion: Dict[str, Any], modo_estrategia: str, modelo_ai: RandomForestClassifier = None) -> Dict[str, Any]:
    if modo_estrategia == "LEGACY":
        return evaluar_legacy_ifelse(transaccion)
    elif modo_estrategia == "AI":
        return evaluar_random_forest_ai(transaccion, modelo_ai)
    else:
        raise ValueError(f"Estrategia: ' {modo_estrategia} ' no reconocida por el sistema.")
    
if __name__ == "__main__":
    print("===========================================================")
    print("   INICIALIZANDO MIDDLEWARE DE SEGURIDAD ESTRUCTURADO      ")
    print("===========================================================")

    compra_sospechosa = crear_transaccion(
        tx_id="TX-99823",
        monto=11500.00,
        hora=4,
        intentos=1,
        distancia=920.50,
        antiguedad=1
    )

    modelo_inteligente = inicializar_y_entrenar_ai()

    print("\n[GATEWAY] configurando flujo de procesamiento hacia: LEGACY")
    resultado_legacy = procesar_pago(compra_sospechosa, modo_estrategia="LEGACY")

    # CORREGIDO: 'transaction_id' cambiado a 'transaccion_id'
    print(f"\n[RESUKTADO LEGACY]")
    print(f"ID Transaccion: {compra_sospechosa['transaccion_id']}") 
    print(f"Estrategia: {resultado_legacy['strategy_used']}")
    print(f"Estado_recibo: {'APROBADO' if resultado_legacy['is_approved'] else 'BLOQUEADO POR FRAUDE'}")
    print(f"indice Riesgo: {resultado_legacy['score_fraudulento'] * 100}%")
    print("Nota: El codigo estructurado clasico arruino la experiencia del cliente legitimo.")

    # CORREGIDO: Todo este bloque ahora está correctamente indentado dentro del __main__
    print("\n" + "="*66)

    print("\n[GATEWAY] configurando flujo de procesamiento hacia: AI")
    # CORREGIDO: Se corrigió el nombre de la variable 'resultado_ai' (tenía doble s)
    resultado_ai = procesar_pago(compra_sospechosa, modo_estrategia="AI", modelo_ai=modelo_inteligente)

    # CORREGIDO: 'transaction_id' cambiado a 'transaccion_id'
    print(f"\n[RESULTADO INTELIGENTE AI]")
    print(f"ID Transacción: {compra_sospechosa['transaccion_id']}")
    print(f"Estrategia:     {resultado_ai['strategy_used']}")
    print(f"Estado Recibo:  {'APROBADO' if resultado_ai['is_approved'] else '¡BLOQUEADO POR FRAUDE!'}")
    print(f"Índice Riesgo:  {resultado_ai['score_fraudulento'] * 100}%")
    print("Nota: El Bosque redujo el ruido estructurado analizando las variables de manera óptima.")
    print("==========================================================")