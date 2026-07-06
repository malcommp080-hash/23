from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List, Dict, Any
import os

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


class DecisionTreeAIStrategy(DetectionStrategy):
    def __init__(self, dataset_path: str = "transacciones_licitas.txt"):
        self._model = DecisionTreeClassifier(max_depth=5, random_state=42)
        self._features_names = ["monto", "hora", "intentos", "distancia", "antiguedad"]
        self._dataset_path = dataset_path
        self._is_trained = False
        self._load_and_train_from_file()

    def _load_and_train_from_file(self) -> None:
        # Encuentra la carpeta exacta donde está guardado este script (name.py)
        base_dir = os.path.dirname(os.path.abspath(__file__))
        # Une la carpeta del script con el nombre del archivo txt
        ruta_completa = os.path.join(base_dir, self._dataset_path)

        print(f'[AI-Engine] Cargando registros históricos desde {ruta_completa}...')
        
        if not os.path.exists(ruta_completa):
            raise FileNotFoundError(f"No se encontró el archivo de datos en: {ruta_completa}")
            
        # Leemos el archivo de texto usando la ruta absoluta calculada
        df = pd.read_csv(ruta_completa, sep=",")
        
        X = df[self._features_names]
        y = df["es_fraude"]
        
        # El algoritmo calcula la entropía/Gini y corta los datos en un árbol
        self._model.fit(X, y)
        self._is_trained = True
        print(f"[AI-Engine] ¡Árbol de Decisión estructurado con éxito usando {len(df)} registros!")

        print("\n --- REGLAS LÓGICAS AUTOGENERADAS POR EL ÁRBOL (IF/ELSE AUTOMÁTICOS)---")
        reglas_texto = export_text(self._model, feature_names=self._features_names)
        print(reglas_texto)
        print("----------------------------------------------------------------")

    def evaluate(self, transaction: TransactionRequest) -> FraudEvaluationResult:
        """PUNTO CRÍTICO PARA LA PREDICCIÓN DEL FRAUDE"""
        features = [[
            transaction.monto_transaccion,
            transaction.hora_del_dia,
            transaction.intentos_fallidos_previos,
            transaction.distancia_km,
            transaction.antiguedad_cuenta_dias
        ]]

        probabilidades = self._model.predict_proba(features)[0]

        if len(self._model.classes_) == 1:
            clase_unica = self._model.classes_[0]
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
        if hasattr(self, '_initialized'): 
            return
        self._strategy: DetectionStrategy = None
        self._initialized = True

    def set_strategy(self, strategy: DetectionStrategy) -> None:
        print(f"\n[Gateway] Inyectando nueva estrategia: {strategy.__class__.__name__}")
        self._strategy = strategy

    def process_payment(self, transaction: TransactionRequest) -> FraudEvaluationResult:
        return self._strategy.evaluate(transaction)
    

if __name__ == "__main__":
    gateway = AntiFraudService()

    compra_entrante = TransactionRequest(
        transaction_id="TX-77411",
        monto_transaccion=12500.00,
        hora_del_dia=3,
        intentos_fallidos_previos=4,
        distancia_km=850.00,
        antiguedad_cuenta_dias=1
    )

    # Nota: Aquí se asume que 'transacciones_licitas.txt' está en la misma carpeta 'Modelos' que este script
    gateway.set_strategy(DecisionTreeAIStrategy(dataset_path="transacciones_posible_fraude.txt"))

    # Procesamos el pago
    resultado = gateway.process_payment(compra_entrante)

    print(f"\n[RESULTADO DE LA EVALUACIÓN]")
    print(f"ID Transacción: {compra_entrante.transaction_id}")
    print(f"Motor Utilizado: {resultado.strategy_used}")
    print(f"Resultado Final: {'APROBADO' if resultado.is_approved else '¡RECHAZADO POR RIESGO DE FRAUDE!'}")
    print(f"Score de Riesgo: {resultado.score_fraudulento * 100}%")