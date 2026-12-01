
ESPECIES = {
    "Apple": "Macieira",
    "Blueberry": "Mirtilo",
    "Cherry_(including_sour)": "Cerejeira",
    "Corn_(maize)": "Milho",
    "Grape": "Videira",
    "Orange": "Laranjeira",
    "Peach": "Pessegueiro",
    "Pepper,_bell": "Pimentão",
    "Potato": "Batateira",
    "Raspberry": "Framboeseira",
    "Soybean": "Soja",
    "Squash": "Abóbora",
    "Strawberry": "Morangueiro",
    "Tomato": "Tomateiro"
}

DOENCAS = {
    "Apple_scab": "Sarna da macieira",
    "Black_rot": "Podridão negra",
    "Cedar_apple_rust": "Ferrugem da macieira",
    "healthy": "Saudável",
    "Powdery_mildew": "Oídio",
    "Cercospora_leaf_spot Gray_leaf_spot": "Cercosporiose",
    "Common_rust_": "Ferrugem comum",
    "Northern_Leaf_Blight": "Helmintosporiose",
    "Esca_(Black_Measles)": "Esca da videira",
    "Leaf_blight_(Isariopsis_Leaf_Spot)": "Mancha foliar de Isariopsis",
    "Haunglongbing_(Citrus_greening)": "Greening (HLB)",
    "Bacterial_spot": "Mancha bacteriana",
    "Early_blight": "Pinta-preta",
    "Late_blight": "Requeima",
    "Leaf_scorch": "Queima das folhas",
    "Leaf_Mold": "Mofo foliar",
    "Septoria_leaf_spot": "Septoriose",
    "Spider_mites Two-spotted_spider_mite": "Ácaro-rajado",
    "Target_Spot": "Mancha-alvo",
    "Tomato_Yellow_Leaf_Curl_Virus": "Vírus do enrolamento amarelo",
    "Tomato_mosaic_virus": "Vírus do mosaico do tomateiro"
}

DESCRICOES = {
    "Apple_scab":
        "Doença fúngica que pode causar manchas escuras nas folhas e frutos.",

    "Black_rot":
        "Doença fúngica associada a manchas e necrose dos tecidos vegetais.",

    "Cedar_apple_rust":
        "Doença fúngica que pode provocar manchas amareladas ou alaranjadas.",

    "healthy":
        "A imagem apresenta características semelhantes às folhas saudáveis do conjunto de treinamento.",

    "Powdery_mildew":
        "Doença fúngica caracterizada por uma camada esbranquiçada sobre as folhas.",

    "Cercospora_leaf_spot Gray_leaf_spot":
        "Doença fúngica que pode produzir lesões alongadas e acinzentadas nas folhas.",

    "Common_rust_":
        "Doença fúngica caracterizada por pequenas pústulas de coloração marrom.",

    "Northern_Leaf_Blight":
        "Doença fúngica que pode causar lesões alongadas nas folhas do milho.",

    "Esca_(Black_Measles)":
        "Complexo de doenças da videira que pode afetar folhas e tecidos lenhosos.",

    "Leaf_blight_(Isariopsis_Leaf_Spot)":
        "Doença associada ao aparecimento de manchas e necrose nas folhas da videira.",

    "Haunglongbing_(Citrus_greening)":
        "Doença bacteriana grave dos citros, associada ao amarelecimento irregular das folhas.",

    "Bacterial_spot":
        "Doença bacteriana que pode causar pequenas manchas escuras nas folhas.",

    "Early_blight":
        "Doença fúngica que pode produzir manchas escuras com anéis concêntricos.",

    "Late_blight":
        "Doença causada por um oomiceto, associada a lesões escuras e rápida deterioração dos tecidos.",

    "Leaf_scorch":
        "Doença foliar associada a manchas e áreas ressecadas nas folhas.",

    "Leaf_Mold":
        "Doença fúngica que pode provocar manchas amareladas e crescimento de fungos nas folhas.",

    "Septoria_leaf_spot":
        "Doença fúngica caracterizada por pequenas manchas circulares nas folhas.",

    "Spider_mites Two-spotted_spider_mite":
        "Infestação por ácaros que pode provocar descoloração e danos às folhas.",

    "Target_Spot":
        "Doença fúngica associada a manchas que podem apresentar formato semelhante a um alvo.",

    "Tomato_Yellow_Leaf_Curl_Virus":
        "Doença viral associada ao amarelecimento e enrolamento das folhas.",

    "Tomato_mosaic_virus":
        "Doença viral que pode provocar alterações na coloração e deformações nas folhas."
}


def traduzir_classe(classe):
    especie, doenca = classe.split("___", 1)

    return {
        "especie": ESPECIES.get(especie, especie),
        "doenca": DOENCAS.get(doenca, doenca),
        "saudavel": doenca == "healthy",
        "descricao": DESCRICOES.get(
            doenca,
            "Descrição não disponível."
        )
    }

