# AgroVision AI

## ClassificaÃ§Ã£o inteligente de doenÃ§as em plantas

O AgroVision AI Ã© um software desenvolvido para aplicar tÃ©cnicas de InteligÃªncia Artificial na identificaÃ§Ã£o de espÃ©cies vegetais e possÃ­veis doenÃ§as por meio da anÃ¡lise de imagens de folhas.

O projeto utiliza Redes Neurais Convolucionais (CNNs), treinadas com o dataset PlantVillage, e disponibiliza uma interface interativa desenvolvida com Streamlit.

## Objetivos

- Aplicar redes neurais artificiais a um problema real da agricultura.
- Identificar espÃ©cies vegetais e possÃ­veis doenÃ§as.
- Comparar diferentes arquiteturas de redes neurais convolucionais.
- Analisar a influÃªncia da quantidade de camadas convolucionais na acurÃ¡cia.
- Integrar o modelo treinado a um software funcional.
- Identificar limitaÃ§Ãµes e propor melhorias futuras.

## Funcionalidades

- Upload de imagens nos formatos JPG, JPEG e PNG.
- IdentificaÃ§Ã£o de 14 espÃ©cies vegetais.
- ClassificaÃ§Ã£o em 38 categorias.
- IdentificaÃ§Ã£o de folhas saudÃ¡veis e possÃ­veis doenÃ§as.
- ApresentaÃ§Ã£o da pontuaÃ§Ã£o da classificaÃ§Ã£o.
- ExibiÃ§Ã£o das trÃªs classificaÃ§Ãµes mais provÃ¡veis.
- DescriÃ§Ã£o das condiÃ§Ãµes fitossanitÃ¡rias.
- Alerta para classificaÃ§Ãµes com pontuaÃ§Ã£o inferior a 70%.
- Painel de comparaÃ§Ã£o do desempenho das redes neurais.

## Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python 3.12 | Linguagem de programaÃ§Ã£o |
| TensorFlow | Treinamento e execuÃ§Ã£o da rede neural |
| Keras | ConstruÃ§Ã£o das arquiteturas CNN |
| Streamlit | Interface web |
| NumPy | Processamento de dados |
| Pandas | OrganizaÃ§Ã£o dos resultados |
| Pillow | ManipulaÃ§Ã£o de imagens |
| Google Colab | Treinamento com GPU |
| Visual Studio Code | Desenvolvimento do software |
| Git e GitHub | Controle de versÃ£o |

## Dataset

O treinamento foi realizado utilizando o dataset PlantVillage, composto por imagens de folhas saudÃ¡veis e folhas com diferentes condiÃ§Ãµes fitossanitÃ¡rias.

Foram utilizadas 38 categorias distribuÃ­das entre 14 tipos de plantas:

- Macieira
- Mirtilo
- Cerejeira
- Milho
- Videira
- Laranjeira
- Pessegueiro
- PimentÃ£o
- Batateira
- Framboeseira
- Soja
- AbÃ³bora
- Morangueiro
- Tomateiro

As imagens foram redimensionadas para 128 Ã— 128 pixels, utilizando trÃªs canais de cores RGB.

## Arquiteturas avaliadas

Foram desenvolvidas trÃªs redes neurais convolucionais, variando a quantidade de camadas convolucionais e filtros.

| Modelo | Camadas convolucionais | Filtros | AcurÃ¡cia de validaÃ§Ã£o | Loss de validaÃ§Ã£o |
|---|---:|---|---:|---:|
| CNN 1 | 1 | 32 | 63,05% | 1,306729 |
| CNN 2 | 2 | 32, 64 | 83,69% | 0,530958 |
| CNN 3 | 3 | 32, 64, 128 | 92,02% | 0,263386 |

As mÃ©tricas apresentadas correspondem Ã  reavaliaÃ§Ã£o dos modelos apÃ³s a remoÃ§Ã£o de imagens duplicadas dos conjuntos de validaÃ§Ã£o e teste.

### ParÃ¢metros de treinamento

- Ã‰pocas: 10
- Otimizador: Adam
- Taxa de aprendizado: 0,001
- FunÃ§Ã£o de perda: Sparse Categorical Crossentropy
- FunÃ§Ã£o de ativaÃ§Ã£o intermediÃ¡ria: ReLU
- FunÃ§Ã£o de ativaÃ§Ã£o de saÃ­da: Softmax
- DimensÃ£o das imagens: 128 Ã— 128 Ã— 3
- NormalizaÃ§Ã£o: camada Rescaling
- Ambiente de treinamento: Google Colab com GPU NVIDIA T4

## Modelo selecionado

A CNN 3 foi selecionada por apresentar o melhor desempenho no conjunto de validaÃ§Ã£o.

Sua arquitetura Ã© composta por:

1. Camada de normalizaÃ§Ã£o Rescaling.
2. Camada convolucional com 32 filtros.
3. Camada MaxPooling2D.
4. Camada convolucional com 64 filtros.
5. Camada MaxPooling2D.
6. Camada convolucional com 128 filtros.
7. Camada MaxPooling2D.
8. Camada GlobalAveragePooling2D.
9. Camada Dense com 128 neurÃ´nios e ativaÃ§Ã£o ReLU.
10. Camada Dense com 38 neurÃ´nios e ativaÃ§Ã£o Softmax.

Total de parÃ¢metros treinÃ¡veis: 114.662.

## Resultados finais

A CNN 3 apresentou os seguintes resultados no conjunto de teste:

| MÃ©trica | Resultado |
|---|---:|
| AcurÃ¡cia | 92,10% |
| PrecisÃ£o macro | 90,74% |
| Recall macro | 88,80% |
| F1-score macro | 89,52% |
| Loss de teste | 0,258303 |
| Imagens avaliadas | 8.138 |
| ClassificaÃ§Ãµes corretas | 7.495 |
| ClassificaÃ§Ãµes incorretas | 643 |

O aumento da quantidade de camadas convolucionais e filtros apresentou uma associaÃ§Ã£o positiva com a acurÃ¡cia nas arquiteturas avaliadas.

Entre a CNN 1 e a CNN 3, foi observado um aumento de 28,97 pontos percentuais na acurÃ¡cia de validaÃ§Ã£o.

## Testes funcionais

ApÃ³s a integraÃ§Ã£o do modelo ao software, foram realizados testes utilizando fotografias de diferentes plantas.

| Planta | CondiÃ§Ã£o prevista | PontuaÃ§Ã£o |
|---|---|---:|
| Milho | Helmintosporiose | 70,02% |
| Morangueiro | Queima das folhas | NÃ£o registrada |
| Videira | Esca da videira | 59,82% |

Os testes demonstraram o funcionamento da aplicaÃ§Ã£o e a identificaÃ§Ã£o das trÃªs espÃ©cies vegetais.

No caso da videira, a segunda classificaÃ§Ã£o apresentada foi podridÃ£o negra, com pontuaÃ§Ã£o de 40,05%, demonstrando a incerteza do modelo diante de condiÃ§Ãµes visualmente semelhantes.

As doenÃ§as previstas nÃ£o foram confirmadas por avaliaÃ§Ã£o especializada. Portanto, esses testes constituem evidÃªncias funcionais do software, e nÃ£o uma validaÃ§Ã£o agronÃ´mica.

## Estrutura do projeto

    AgroVision-AI/
    â”œâ”€â”€ .streamlit/
    â”‚   â””â”€â”€ config.toml
    â”œâ”€â”€ assets/
    â”œâ”€â”€ models/
    â”‚   â”œâ”€â”€ classes.json
    â”‚   â””â”€â”€ modelo_plantas.keras
    â”œâ”€â”€ app.py
    â”œâ”€â”€ classificador.py
    â”œâ”€â”€ doencas.py
    â”œâ”€â”€ teste_modelo.py
    â”œâ”€â”€ requirements.txt
    â”œâ”€â”€ .gitignore
    â””â”€â”€ README.md

## Como executar

### 1. Clonar o repositÃ³rio

    git clone https://github.com/JayneTB/AgroVision-AI.git
    cd AgroVision-AI

### 2. Criar o ambiente virtual

    python -m venv .venv

### 3. Ativar o ambiente virtual no Windows

    .\.venv\Scripts\Activate.ps1

### 4. Instalar as dependÃªncias

    python -m pip install -r requirements.txt

### 5. Testar o modelo

    python teste_modelo.py

### 6. Executar a aplicaÃ§Ã£o

    python -m streamlit run app.py

A aplicaÃ§Ã£o estarÃ¡ disponÃ­vel em:

http://localhost:8501

## LimitaÃ§Ãµes

- O dataset possui imagens obtidas predominantemente em condiÃ§Ãµes controladas.
- Existe desbalanceamento entre as categorias.
- Algumas doenÃ§as apresentam caracterÃ­sticas visuais semelhantes.
- O desempenho em condiÃ§Ãµes reais de cultivo ainda nÃ£o foi validado.
- O modelo nÃ£o possui uma categoria especÃ­fica para espÃ©cies desconhecidas.
- As pontuaÃ§Ãµes Softmax nÃ£o foram calibradas.
- A seleÃ§Ã£o inicial dos checkpoints ocorreu antes da remoÃ§Ã£o de imagens duplicadas entre os conjuntos.
- A verificaÃ§Ã£o por hashes identificou duplicatas exatas, mas nÃ£o garante a ausÃªncia de imagens visualmente semelhantes.

## Trabalhos futuros

- AplicaÃ§Ã£o de tÃ©cnicas de Data Augmentation.
- UtilizaÃ§Ã£o de Dropout e outras estratÃ©gias de regularizaÃ§Ã£o.
- Balanceamento das categorias.
- AvaliaÃ§Ã£o de arquiteturas com Transfer Learning.
- InclusÃ£o de imagens obtidas em condiÃ§Ãµes reais de cultivo.
- ImplementaÃ§Ã£o de mecanismos para detectar espÃ©cies desconhecidas.
- CalibraÃ§Ã£o das pontuaÃ§Ãµes de classificaÃ§Ã£o.
- AplicaÃ§Ã£o de Grad-CAM para interpretaÃ§Ã£o das previsÃµes.

## Aviso

O AgroVision AI Ã© um protÃ³tipo acadÃªmico desenvolvido para fins educacionais. Seus resultados nÃ£o substituem diagnÃ³sticos realizados por profissionais especializados.

## Autora

**Jayne Thais Budny**

Engenharia de Software â€” UNIJUÃ

Disciplina: InteligÃªncia Artificial

2026
