"""Baixa as agendas semanais do JWST publicadas pelo STScI e grava um .zip com os arquivos originais.

Uso: python scripts/baixar_agendas.py dados/agendas_jwst.zip

Os arquivos entram no .zip exatamente como foram baixados, sem nenhuma alteração.
A página do STScI acrescenta uma agenda nova por semana, então rodar de novo traz arquivos mais recentes
do que os da versão usada no notebook.
"""
import re
import sys
import urllib.request
import zipfile

PAGINA = "https://www.stsci.edu/jwst/science-execution/observing-schedules"
SITE = "https://www.stsci.edu"
CABECALHO = {"User-Agent": "Mozilla/5.0"}


def baixar(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=CABECALHO), timeout=60) as resposta:
        return resposta.read()


def main(destino):
    html = baixar(PAGINA).decode("utf-8", errors="replace")
    caminhos = sorted(set(re.findall(r'href="(/files/[^"]*/observing-schedules/_documents/[^"]+\.txt)"', html)))
    if not caminhos:
        sys.exit("Nenhuma agenda encontrada: a página do STScI pode ter mudado.")
    with zipfile.ZipFile(destino, "w", compression=zipfile.ZIP_DEFLATED) as pacote:
        for caminho in caminhos:
            pacote.writestr(caminho.rsplit("/", 1)[-1], baixar(SITE + caminho))
    print(f"{len(caminhos)} agendas gravadas em {destino}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "agendas_jwst.zip")
