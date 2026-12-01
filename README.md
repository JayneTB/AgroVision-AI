# AgroVision AI

## Classificação inteligente de doenças em plantas

O AgroVision AI é um software desenvolvido para aplicar técnicas de Inteligência Artificial na identificação de espécies vegetais e possíveis doenças por meio da análise de imagens de folhas.

O projeto utiliza Redes Neurais Convolucionais (CNNs), treinadas com o dataset PlantVillage, e disponibiliza uma interface interativa desenvolvida com Streamlit.

## Objetivos

- Aplicar redes neurais artificiais a um problema real da agricultura.
- Identificar espécies vegetais e possíveis doenças.
- Comparar diferentes arquiteturas de redes neurais convolucionais.
- Analisar a influência da quantidade de camadas convolucionais na acurácia.
- Integrar o modelo treinado a um software funcional.
- Identificar limitações e propor melhorias futuras.

## Funcionalidades

- Upload de imagens nos formatos JPG, JPEG e PNG.
- Identificação de 14 espécies vegetais.
- Classificação em 38 categorias.
- Identificação de folhas saudáveis e possíveis doenças.
- Apresentação da pontuação da classificação.
- Exibição das três classificações mais prováveis.
- Descrição das condições fitossanitárias.
- Alerta para classificações com pontuação inferior a 70%.
- Painel de comparação do desempenho das redes neurais.

## Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python 3.12 | Linguagem de programação |
| TensorFlow | Treinamento e execução da rede neural |
| Keras | Construção das arquiteturas CNN |
| Streamlit | Interface web |
| NumPy | Processamento de dados |
| Pandas | Organização dos resultados |
| Pillow | Manipulação de imagens |
| Google Colab | Treinamento com GPU |
| Visual Studio Code | Desenvolvimento do software |
| Git e GitHub | Controle de versão |

## Dataset

O treinamento foi realizado utilizando o dataset PlantVillage, composto por imagens de folhas saudáveis e folhas com diferentes condições fitossanitárias.

Foram utilizadas 38 categorias distribuídas entre 14 tipos de plantas:

- Macieira
- Mirtilo
- Cerejeira
- Milho
- Videira
- Laranjeira
- Pessegueiro
- Pimentão
- Batateira
- Framboeseira
- Soja
- Abóbora
- Morangueiro
- Tomateiro

As imagens foram redimensionadas para 128 × 128 pixels, utilizando três canais de cores RGB.

## Arquiteturas avaliadas

Foram desenvolvidas três redes neurais convolucionais, variando a quantidade de camadas convolucionais e filtros.

| Modelo | Camadas convolucionais | Filtros | Acurácia de validação | Loss de validação |
|---|---:|---|---:|---:|
| CNN 1 | 1 | 32 | 63,05% | 1,306729 |
| CNN 2 | 2 | 32, 64 | 83,69% | 0,530958 |
| CNN 3 | 3 | 32, 64, 128 | 92,02% | 0,263386 |

As métricas apresentadas correspondem à reavaliação dos modelos após a remoção de imagens duplicadas dos conjuntos de validação e teste.

### Parâmetros de treinamento

- Épocas: 10
- Otimizador: Adam
- Taxa de aprendizado: 0,001
- Função de perda: Sparse Categorical Crossentropy
- Função de ativação intermediária: ReLU
- Função de ativação de saída: Softmax
- Dimensão das imagens: 128 × 128 × 3
- Normalização: camada Rescaling
- Ambiente de treinamento: Google Colab com GPU NVIDIA T4

## Modelo selecionado

A CNN 3 foi selecionada por apresentar o melhor desempenho no conjunto de validação.

Sua arquitetura é composta por:

1. Camada de normalização Rescaling.
2. Camada convolucional com 32 filtros.
3. Camada MaxPooling2D.
4. Camada convolucional com 64 filtros.
5. Camada MaxPooling2D.
6. Camada convolucional com 128 filtros.
7. Camada MaxPooling2D.
8. Camada GlobalAveragePooling2D.
9. Camada Dense com 128 neurônios e ativação ReLU.
10. Camada Dense com 38 neurônios e ativação Softmax.

Total de parâmetros treináveis: 114.662.

## Resultados finais

A CNN 3 apresentou os seguintes resultados no conjunto de teste:

| Métrica | Resultado |
|---|---:|
| Acurácia | 92,10% |
| Precisão macro | 90,74% |
| Recall macro | 88,80% |
| F1-score macro | 89,52% |
| Loss de teste | 0,258303 |
| Imagens avaliadas | 8.138 |
| Classificações corretas | 7.495 |
| Classificações incorretas | 643 |

O aumento da quantidade de camadas convolucionais e filtros apresentou uma associação positiva com a acurácia nas arquiteturas avaliadas.

Entre a CNN 1 e a CNN 3, foi observado um aumento de 28,97 pontos percentuais na acurácia de validação.

## Testes funcionais

Após a integração do modelo ao software, foram realizados testes utilizando fotografias de diferentes plantas.

| Planta | Condição prevista | Pontuação |
|---|---|---:|
| Milho | Helmintosporiose | 70,02% |
| Morangueiro | Queima das folhas | Não registrada |
| Videira | Esca da videira | 59,82% |

Os testes demonstraram o funcionamento da aplicação e a identificação das três espécies vegetais.

No caso da videira, a segunda classificação apresentada foi podridão negra, com pontuação de 40,05%, demonstrando a incerteza do modelo diante de condições visualmente semelhantes.

As doenças previstas não foram confirmadas por avaliação especializada. Portanto, esses testes constituem evidências funcionais do software, e não uma validação agronômica.

## Estrutura do projeto

    AgroVision-AI/
    ├── .streamlit/
    │   └── config.toml
    ├── assets/
    ├── models/
    │   ├── classes.json
    │   └── modelo_plantas.keras
    ├── app.py
    ├── classificador.py
    ├── doencas.py
    ├── teste_modelo.py
    ├── requirements.txt
    ├── .gitignore
    └── README.md

## Como executar

### 1. Clonar o repositório

    git clone https://github.com/JayneTB/AgroVision-AI.git
    cd AgroVision-AI

### 2. Criar o ambiente virtual

    python -m venv .venv

### 3. Ativar o ambiente virtual no Windows

    .\.venv\Scripts\Activate.ps1

### 4. Instalar as dependências

    python -m pip install -r requirements.txt

### 5. Testar o modelo

    python teste_modelo.py

### 6. Executar a aplicação

    python -m streamlit run app.py

A aplicação estará disponível em:

http://localhost:8501

## Limitações

- O dataset possui imagens obtidas predominantemente em condições controladas.
- Existe desbalanceamento entre as categorias.
- Algumas doenças apresentam características visuais semelhantes.
- O desempenho em condições reais de cultivo ainda não foi validado.
- O modelo não possui uma categoria específica para espécies desconhecidas.
- As pontuações Softmax não foram calibradas.
- A seleção inicial dos checkpoints ocorreu antes da remoção de imagens duplicadas entre os conjuntos.
- A verificação por hashes identificou duplicatas exatas, mas não garante a ausência de imagens visualmente semelhantes.

## Trabalhos futuros

- Aplicação de técnicas de Data Augmentation.
- Utilização de Dropout e outras estratégias de regularização.
- Balanceamento das categorias.
- Avaliação de arquiteturas com Transfer Learning.
- Inclusão de imagens obtidas em condições reais de cultivo.
- Implementação de mecanismos para detectar espécies desconhecidas.
- Calibração das pontuações de classificação.
- Aplicação de Grad-CAM para interpretação das previsões.

## Aviso

O AgroVision AI é um protótipo acadêmico desenvolvido para fins educacionais. Seus resultados não substituem diagnósticos realizados por profissionais especializados.

## Autora

**Jayne Thais Budny**

Engenharia de Software — UNIJUÍ

Disciplina: Inteligência Artificial

2026