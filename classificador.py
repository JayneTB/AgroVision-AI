
import json
import numpy as np
import tensorflow as tf

from pathlib import Path
from PIL import Image, ImageOps
from doencas import traduzir_classe


BASE_DIR = Path(__file__).resolve().parent

MODELO_PATH = BASE_DIR / "models" / "modelo_plantas.keras"
CLASSES_PATH = BASE_DIR / "models" / "classes.json"


class ClassificadorPlantas:

    def __init__(self):

        self.modelo = tf.keras.models.load_model(
            MODELO_PATH,
            compile=False
        )

        with open(CLASSES_PATH, "r", encoding="utf-8") as arquivo:
            self.classes = json.load(arquivo)

        self.altura = self.modelo.input_shape[1]
        self.largura = self.modelo.input_shape[2]

        if len(self.classes) != self.modelo.output_shape[-1]:
            raise ValueError(
                "Quantidade de classes incompatível com o modelo."
            )

    def preparar_imagem(self, imagem):

        imagem = ImageOps.exif_transpose(imagem)
        imagem = imagem.convert("RGB")

        array = np.asarray(imagem, dtype=np.float32)

        array = tf.image.resize(
            array,
            (self.altura, self.largura),
            method="bilinear"
        ).numpy()

        array = np.expand_dims(array, axis=0)

        return array

    def classificar(self, imagem, top_k=3):

        entrada = self.preparar_imagem(imagem)

        probabilidades = self.modelo.predict(
            entrada,
            verbose=0
        )[0]

        indices = np.argsort(probabilidades)[::-1][:top_k]

        resultados = []

        for indice in indices:

            classe = self.classes[int(indice)]
            informacoes = traduzir_classe(classe)

            resultados.append({
                "classe": classe,
                "especie": informacoes["especie"],
                "doenca": informacoes["doenca"],
                "saudavel": informacoes["saudavel"],
                "descricao": informacoes["descricao"],
                "confianca": float(probabilidades[indice])
            })

        return resultados
