
import json
import numpy as np
import tensorflow as tf

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

MODELO_PATH = BASE_DIR / "models" / "modelo_plantas.keras"
CLASSES_PATH = BASE_DIR / "models" / "classes.json"

print("=" * 50)
print("AGROVISION AI - TESTE DO MODELO")
print("=" * 50)

print("\nTensorFlow:", tf.__version__)

print("\nCarregando modelo...")

modelo = tf.keras.models.load_model(
    MODELO_PATH,
    compile=False
)

with open(CLASSES_PATH, "r", encoding="utf-8") as arquivo:
    classes = json.load(arquivo)

print("\nModelo carregado com sucesso!")

print("Quantidade de classes:", len(classes))
print("Formato de entrada:", modelo.input_shape)
print("Formato de saída:", modelo.output_shape)
print("Total de parâmetros:", modelo.count_params())

# Criar uma imagem artificial para testar a inferência

imagem_teste = np.zeros(
    (1, 128, 128, 3),
    dtype=np.float32
)

previsao = modelo.predict(
    imagem_teste,
    verbose=0
)

# Validar o funcionamento da rede neural

assert len(classes) == 38
assert previsao.shape == (1, len(classes))
assert np.isfinite(previsao).all()
assert np.isclose(previsao.sum(), 1.0)

print("\nFormato da previsão:", previsao.shape)
print("Soma das probabilidades:", previsao.sum())

print("\nTESTE CONCLUÍDO COM SUCESSO!")

print("\nArquitetura da rede neural:")

modelo.summary()
