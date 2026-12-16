import json
from collections import Counter
from pathlib import Path

BASE = Path(__file__).parent
ARQUIVO_DADOS = BASE / "dados" / "videos.json"
ARQUIVO_RELATORIO = BASE / "relatorio.md"

VEREDITOS_PERMITIDOS = {"fato", "mito", "metade_metade", "sem_prova"}
STATUS_PERMITIDOS = {"publicado", "reserva"}
CAMPOS_OBRIGATORIOS = {"numero", "tema", "veredito", "status"}


def carregar_videos():
    with ARQUIVO_DADOS.open(encoding="utf-8") as arquivo:
        return json.load(arquivo)


def validar_videos(videos):
    numeros_vistos = set()
    for video in videos:
        campos_faltando = CAMPOS_OBRIGATORIOS - video.keys()
        if campos_faltando:
            raise ValueError(f"Vídeo {video} sem os campos: {campos_faltando}")
        if video["numero"] in numeros_vistos:
            raise ValueError(f"Número duplicado: {video['numero']}")
        numeros_vistos.add(video["numero"])
        if video["veredito"] not in VEREDITOS_PERMITIDOS:
            raise ValueError(f"Veredito inválido no {video['numero']}: {video['veredito']}")
        if video["status"] not in STATUS_PERMITIDOS:
            raise ValueError(f"Status inválido no {video['numero']}: {video['status']}")


def mostrar_por_veredito(videos, veredito_procurado):
    print(f"\nVeredito: {veredito_procurado}")
    for video in videos:
        if video["veredito"] == veredito_procurado:
            print(f"  {video['numero']} - {video['tema']} ({video['status']})")


def gerar_relatorio(videos):
    por_veredito = Counter(video["veredito"] for video in videos)
    por_status = Counter(video["status"] for video in videos)
    linhas = [
        "# Relatório dos vídeos Fato N Fake",
        "",
        f"Total de vídeos: {len(videos)}",
        "",
        "## Por veredito",
        "",
    ]
    for veredito in sorted(por_veredito):
        linhas.append(f"- {veredito}: {por_veredito[veredito]}")
    linhas += ["", "## Por status", ""]
    for status in sorted(por_status):
        linhas.append(f"- {status}: {por_status[status]}")
    linhas.append("")
    ARQUIVO_RELATORIO.write_text("\n".join(linhas), encoding="utf-8")


def main():
    videos = carregar_videos()
    validar_videos(videos)
    print(f"{len(videos)} vídeos carregados e validados.")
    for veredito in ("mito", "metade_metade", "sem_prova"):
        mostrar_por_veredito(videos, veredito)
    gerar_relatorio(videos)
    print("\nRelatório gerado em relatorio.md")


if __name__ == "__main__":
    main()
