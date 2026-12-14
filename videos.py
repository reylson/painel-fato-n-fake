videos = [
    {"numero": "001", "tema": "Tubarões mais velhos que as árvores", "veredito": "fato"},
    {"numero": "002", "tema": "Polvo com três corações", "veredito": "fato"},
    {"numero": "003", "tema": "Oxford mais velha que o Império Asteca", "veredito": "fato"},
    {"numero": "004", "tema": "Mel de 3.000 anos", "veredito": "metade/metade"},
    {"numero": "005", "tema": "Torre Eiffel cresce no verão", "veredito": "fato"},
    {"numero": "006", "tema": "Coração da baleia-azul", "veredito": "metade/metade"},
    {"numero": "007", "tema": "Ilha da Queimada Grande", "veredito": "fato"},
    {"numero": "008", "tema": "Aranhas dormindo", "veredito": "mito"},
    {"numero": "009", "tema": "Manga com leite", "veredito": "mito"},
]


def mostrar_por_veredito(lista_de_videos, veredito_procurado):
    for video in lista_de_videos:
        if video["veredito"] == veredito_procurado:
            print(f'{video["numero"]} - {video["tema"]}')
print("Vídeos que são mito:")
mostrar_por_veredito(videos, "mito")

print("\nVídeos metade/metade:")
mostrar_por_veredito(videos, "metade/metade")