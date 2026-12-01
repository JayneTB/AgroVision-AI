
import streamlit as st
import pandas as pd

from PIL import Image, ImageOps
from classificador import ClassificadorPlantas


st.set_page_config(
    page_title="AgroVision AI",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)


st.markdown("""
<style>

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
}

.banner {
    background: linear-gradient(120deg, #123524, #2E7D32);
    padding: 35px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}

.banner h1 {
    color: white;
    margin: 0;
    font-size: 42px;
}

.banner p {
    color: #DCEEDC;
    font-size: 17px;
    margin-top: 10px;
}

[data-testid="stMetric"] {
    background-color: white;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #DCE8DA;
}

.stButton > button {
    background-color: #2E7D32;
    color: white;
    border-radius: 10px;
    border: none;
    min-height: 48px;
}

.stButton > button:hover {
    background-color: #1B5E20;
    color: white;
}

</style>
""", unsafe_allow_html=True)


@st.cache_resource
def carregar_classificador():
    return ClassificadorPlantas()


with st.sidebar:

    st.title("🌱 AgroVision AI")

    st.caption("Inteligência Artificial aplicada à agricultura")

    pagina = st.radio(
        "Navegação",
        [
            "Analisar planta",
            "Sobre o projeto",
            "Desempenho do modelo"
        ]
    )

    st.divider()

    st.subheader("Informações técnicas")

    st.write("Modelo: CNN 3")
    st.write("Dataset: PlantVillage")
    st.write("Classes: 38")
    st.write("Espécies: 14")
    st.write("Entrada: 128 × 128 RGB")
    st.write("Framework: TensorFlow")

    st.divider()

    st.caption(
        "Projeto acadêmico de Engenharia de Software — "
        "Disciplina de Inteligência Artificial."
    )


st.markdown("""
<div class="banner">
    <h1>🌱 AgroVision AI</h1>
    <p>
        Classificação inteligente de doenças em plantas
        utilizando redes neurais convolucionais.
    </p>
</div>
""", unsafe_allow_html=True)


col1, col2, col3, col4 = st.columns(4)

col1.metric("Acurácia de teste", "92,10%")
col2.metric("Espécies", "14")
col3.metric("Categorias", "38")
col4.metric("Parâmetros", "114.662")

st.divider()


if pagina == "Analisar planta":

    st.header("Análise inteligente de plantas")

    st.write(
        "Envie uma fotografia de uma folha para que "
        "a inteligência artificial realize sua classificação."
    )

    arquivo = st.file_uploader(
        "Selecione uma fotografia",
        type=["jpg", "jpeg", "png"],
        help="Utilize imagens nítidas de uma única folha."
    )

    if arquivo is not None:

        try:

            imagem = Image.open(arquivo)
            imagem = ImageOps.exif_transpose(imagem)
            imagem = imagem.convert("RGB")

            esquerda, direita = st.columns(2)

            with esquerda:

                st.subheader("Imagem enviada")

                st.image(
                    imagem,
                    use_container_width=True
                )

            with direita:

                st.subheader("Resultado da análise")

                if st.button(
                    "Analisar imagem",
                    type="primary",
                    use_container_width=True
                ):

                    with st.spinner(
                        "A inteligência artificial está analisando a imagem..."
                    ):

                        classificador = carregar_classificador()

                        resultados = classificador.classificar(
                            imagem,
                            top_k=3
                        )

                    principal = resultados[0]

                    st.caption("Espécie identificada pelo modelo")
                    st.header(principal["especie"])

                    if principal["saudavel"]:

                        st.success(
                            "Classificação: folha saudável"
                        )

                    else:

                        st.warning(
                            f"Possível condição: {principal['doenca']}"
                        )

                    confianca = principal["confianca"]

                    st.metric(
                        "Pontuação da classificação",
                        f"{confianca * 100:.2f}%"
                    )

                    st.progress(confianca)

                    st.write(principal["descricao"])

                    if confianca < 0.70:

                        st.warning(
                            "Pontuação inferior a 70%. "
                            "Recomenda-se utilizar outra fotografia."
                        )

                    st.divider()

                    st.subheader("Top 3 classificações")

                    for resultado in resultados:

                        st.write(
                            f"**{resultado['especie']} — "
                            f"{resultado['doenca']}**"
                        )

                        st.progress(
                            resultado["confianca"],
                            text=f"{resultado['confianca'] * 100:.2f}%"
                        )

        except Exception as erro:

            st.error(
                "Não foi possível processar a imagem."
            )

            st.caption(str(erro))

    else:

        st.info(
            "Envie uma imagem para iniciar a classificação."
        )

    st.divider()

    st.subheader("Como obter melhores resultados")

    st.markdown("""
    - Fotografe uma única folha.
    - Utilize boa iluminação.
    - Evite imagens desfocadas.
    - Prefira fundos simples.
    - Utilize espécies presentes no conjunto de treinamento.
    """)

    st.warning(
        "O AgroVision AI é um protótipo acadêmico. "
        "Os resultados não substituem uma avaliação agronômica. "
        "A pontuação da rede neural não representa uma "
        "probabilidade de diagnóstico comprovada."
    )


elif pagina == "Sobre o projeto":

    st.header("Sobre o AgroVision AI")

    st.write("""
    O AgroVision AI é um software desenvolvido para aplicar
    técnicas de inteligência artificial na classificação de
    imagens de folhas de plantas.

    O sistema utiliza uma Rede Neural Convolucional (CNN),
    treinada com imagens do dataset PlantVillage, para
    identificar padrões visuais associados a diferentes
    espécies e condições fitossanitárias.
    """)

    st.subheader("Objetivo")

    st.write("""
    Demonstrar a aplicação prática de redes neurais
    artificiais na agricultura e analisar como alterações
    na arquitetura da rede influenciam seu desempenho.
    """)

    st.subheader("Metodologia")

    st.markdown("""
    1. Seleção e organização do dataset PlantVillage.
    2. Preparação das imagens RGB de 128 × 128 pixels.
    3. Treinamento de três arquiteturas CNN.
    4. Comparação dos resultados de validação.
    5. Seleção da arquitetura com melhor desempenho.
    6. Avaliação no conjunto de teste.
    7. Integração do modelo ao software AgroVision AI.
    """)

    st.subheader("Tecnologias utilizadas")

    st.markdown("""
    - Python
    - TensorFlow e Keras
    - Streamlit
    - NumPy
    - Pandas
    - Google Colab
    - Visual Studio Code
    """)

    st.subheader("Espécies reconhecidas")

    especies = [
        "Macieira", "Mirtilo", "Cerejeira", "Milho",
        "Videira", "Laranjeira", "Pessegueiro",
        "Pimentão", "Batateira", "Framboeseira",
        "Soja", "Abóbora", "Morangueiro", "Tomateiro"
    ]

    st.dataframe(
        pd.DataFrame({"Espécies": especies}),
        hide_index=True,
        use_container_width=True
    )


elif pagina == "Desempenho do modelo":

    st.header("Avaliação das redes neurais")

    st.write(
        "Foram treinadas três arquiteturas CNN, "
        "variando a quantidade de camadas convolucionais."
    )

    dados = pd.DataFrame({
        "Modelo": ["CNN 1", "CNN 2", "CNN 3"],
        "Camadas convolucionais": [1, 2, 3],
        "Acurácia de validação (%)": [
            63.05,
            83.69,
            92.02
        ],
        "Loss de validação": [
            1.306729,
            0.530958,
            0.263386
        ]
    })

    st.dataframe(
        dados,
        hide_index=True,
        use_container_width=True
    )

    st.subheader("Comparação da acurácia")

    st.bar_chart(
        dados.set_index("Modelo")[
            "Acurácia de validação (%)"
        ],
        color="#2E7D32"
    )

    st.success(
        "A CNN 3 foi selecionada por apresentar "
        "a maior acurácia no conjunto de validação."
    )

    st.divider()

    st.subheader("Resultados finais — CNN 3")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Acurácia", "92,10%")
    c2.metric("Precisão macro", "90,74%")
    c3.metric("Recall macro", "88,80%")
    c4.metric("F1-score macro", "89,52%")

    st.subheader("Classificações no conjunto de teste")

    c1, c2, c3 = st.columns(3)

    c1.metric("Imagens avaliadas", "8.138")
    c2.metric("Acertos", "7.495")
    c3.metric("Erros", "643")

    resultados = pd.DataFrame({
        "Resultado": ["Acertos", "Erros"],
        "Quantidade": [7495, 643]
    })

    st.bar_chart(
        resultados.set_index("Resultado"),
        color="#2E7D32"
    )

    st.subheader("Limitações")

    st.markdown("""
    - As imagens do PlantVillage possuem condições
      predominantemente controladas.
    - Existe desbalanceamento entre as categorias.
    - O modelo apresenta dificuldades em algumas
      doenças visualmente semelhantes.
    - Imagens duplicadas entre conjuntos foram removidas
      da validação e do teste após o treinamento.
    - A seleção inicial dos checkpoints ocorreu antes
      dessa remoção.
    - A acurácia em fotografias de campo ainda não
      foi comprovada.
    - O modelo não possui uma categoria para
      espécies desconhecidas.
    """)


st.divider()

st.caption(
    "AgroVision AI © 2026 | Projeto acadêmico | "
    "Engenharia de Software"
)
