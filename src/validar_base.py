#!/usr/bin/env python3
"""
Leitura e validação da base de interações da trilogia "Minha Mãe é uma Peça".

Uso, a partir da raiz do repositório:
    python src/validar_base.py

ERRO  = o registro não pode ser lido corretamente (corrigir).
AVISO = merece conferência, mas não impede a leitura.
Código de saída: 0 = sem erros; 1 = há erros.

Formato esperado (ver docs/manual_anotacao.txt):

    data/personagens.txt           ID;nome_canonico;papel;filmes;
    data/interacoes_filmeN.txt     # HH:MM:SS | descrição da cena
                                   personagem1 personagem2 sinal ambiente filme

O tempo (HH:MM:SS na Globoplay) fica no comentário "# HH:MM:SS | ..." imediatamente
anterior ao registro; cada registro herda o último tempo lido. Se um registro trouxer
um sexto campo com o tempo (formato antigo), ele é aceito e conferido com o comentário.
Um comentário "# REVISAR..." ou "# AMBIGUO..." logo antes do registro marca esse
registro como ambíguo.

Convenção de nomes (ver README): prefixo de tipo + nome em português.
    s = str | i = int | f = float | b = bool | l = list | d = dict | t = tuple
    st = set | c = Counter | o = objeto | re = regex compilada | cam = Path
"""
from __future__ import annotations

import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

reId               = re.compile(r"[A-Za-z0-9]+")
reAmbiente         = re.compile(r"[A-Za-z0-9_]+")
reFilme            = re.compile(r"F\d+")
reTempo            = re.compile(r"(?:\d{1,2}:)?\d{1,2}:\d{2}")
reComentarioTempo  = re.compile(r"^#\s*((?:\d{1,2}:)?\d{1,2}:\d{2})\s*\|\s*(.*)$")
tSinais            = ("+", "-", "0")


def para_segundos(sTempo: str) -> int:
    """Converte 'HH:MM:SS' (ou 'MM:SS') em segundos."""
    lPartes = [int(sParte) for sParte in sTempo.split(":")]
    if len(lPartes) == 2:
        lPartes = [0] + lPartes
    iHoras, iMinutos, iSegundos = lPartes
    return iHoras * 3600 + iMinutos * 60 + iSegundos


def formatar_tempo(iSegundos: int) -> str:
    """Converte segundos em 'HH:MM:SS'."""
    return f"{iSegundos // 3600:02d}:{(iSegundos % 3600) // 60:02d}:{iSegundos % 60:02d}"


def _sem_acento_maiusculo(sTexto: str) -> str:
    sBase = unicodedata.normalize("NFD", sTexto)
    return "".join(sLetra for sLetra in sBase if unicodedata.category(sLetra) != "Mn").upper()


class Relatorio:
    """Acumula erros e avisos encontrados na leitura."""

    def __init__(self) -> None:
        self.lErros:  list[str] = []
        self.lAvisos: list[str] = []

    def erro(self, sArquivo: str, iLinha: int, sMensagem: str) -> None:
        self.lErros.append(f"ERRO  {sArquivo}:{iLinha}: {sMensagem}")

    def aviso(self, sArquivo: str, iLinha: int, sMensagem: str) -> None:
        self.lAvisos.append(f"AVISO {sArquivo}:{iLinha}: {sMensagem}")


def ler_dicionario(camArquivo: Path, oRelatorio: Relatorio) -> dict:
    """Lê personagens.txt (ID;nome_canonico;papel;filmes;) e devolve {ID: dados}."""
    dDicionario  = {}
    sNomeArquivo = camArquivo.name
    for iLinha, sLinha in enumerate(camArquivo.read_text(encoding="utf-8").splitlines(), 1):
        if not sLinha.strip() or sLinha.strip().startswith("#"):
            continue
        lCampos = sLinha.split(";")
        if len(lCampos) < 4:
            oRelatorio.erro(sNomeArquivo, iLinha, "menos de 4 campos (ID;nome;papel;filmes)")
            continue
        sId = lCampos[0].strip()
        if not reId.fullmatch(sId):
            oRelatorio.erro(sNomeArquivo, iLinha, f"ID inválido (só letras sem acento e algarismos): {sId!r}")
        if sId in dDicionario:
            oRelatorio.erro(sNomeArquivo, iLinha, f"ID duplicado: {sId}")
        lFilmes = [sFilme.strip() for sFilme in lCampos[3].split(",") if sFilme.strip()]
        for sFilme in lFilmes:
            if not reFilme.fullmatch(sFilme):
                oRelatorio.erro(sNomeArquivo, iLinha, f"filme inválido no dicionário ({sId}): {sFilme!r}")
        dDicionario[sId] = {"nome": lCampos[1].strip(), "papel": lCampos[2].strip(), "filmes": lFilmes}
    return dDicionario


def ler_interacoes(camArquivo: Path, dDicionario: dict, oRelatorio: Relatorio) -> list[dict]:
    """Lê um arquivo interacoes_filmeN.txt e devolve a lista de registros (dicts)."""
    sNome         = camArquivo.name
    oFilmeArquivo = re.search(r"filme(\d+)", sNome)
    sFilmeArquivo = f"F{oFilmeArquivo.group(1)}" if oFilmeArquivo else None
    lLinhas       = camArquivo.read_text(encoding="utf-8").splitlines()

    oBloco        = re.search(r"AMBIENTES USADOS:(.*?)\n#\s*=+", "\n".join(lLinhas), re.S)
    stAmbientesOk = (
        set(re.findall(r"[A-Za-z][A-Za-z0-9_]*", oBloco.group(1).replace("#", " ")))
        if oBloco else set()
    )

    lRegistros       = []
    sTempoAtual      = None
    iSegundosAtual   = None
    sDescricaoAtual  = ""
    bAmbiguoPendente = False
    iMaiorSegundo    = -1
    cVistos          = Counter()

    for iLinha, sLinhaBruta in enumerate(lLinhas, 1):
        sLinha = sLinhaBruta.strip()
        if not sLinha:
            continue

        if sLinha.startswith("#"):
            oTempo = reComentarioTempo.match(sLinha)
            if oTempo:
                iSegundosAtual  = para_segundos(oTempo.group(1))
                sTempoAtual     = formatar_tempo(iSegundosAtual)
                sDescricaoAtual = oTempo.group(2).strip()
                if iSegundosAtual < iMaiorSegundo:
                    oRelatorio.aviso(sNome, iLinha, f"tempo fora de ordem cronológica: {sTempoAtual}")
                iMaiorSegundo = max(iMaiorSegundo, iSegundosAtual)
            if re.search(r"\b(REVISAR|AMBIGUO)\b", _sem_acento_maiusculo(sLinha)):
                bAmbiguoPendente = True
            continue

        lCampos = sLinha.split()
        if len(lCampos) not in (5, 6):
            oRelatorio.erro(sNome, iLinha, f"{len(lCampos)} campos (esperado 5): {sLinha[:60]}")
            continue
        sPersonagemA, sPersonagemB, sSinal, sAmbiente, sFilme = lCampos[:5]

        if sTempoAtual is None:
            oRelatorio.erro(sNome, iLinha, "registro sem comentário de tempo ('# HH:MM:SS | ...') antes dele")
            continue
        if len(lCampos) == 6:
            if not reTempo.fullmatch(lCampos[5]):
                oRelatorio.erro(sNome, iLinha, f"sexto campo não é um tempo válido: {lCampos[5]!r}")
            elif para_segundos(lCampos[5]) != iSegundosAtual:
                oRelatorio.aviso(sNome, iLinha, f"tempo do registro ({lCampos[5]}) difere do comentário ({sTempoAtual})")

        for sId in (sPersonagemA, sPersonagemB):
            if sId not in dDicionario:
                oRelatorio.erro(sNome, iLinha, f"ID fora do dicionário: {sId}")
            elif sFilme not in dDicionario[sId]["filmes"]:
                oRelatorio.aviso(sNome, iLinha, f"{sId} aparece em {sFilme}, mas o dicionário lista {','.join(dDicionario[sId]['filmes'])}")
        if sPersonagemA == sPersonagemB:
            oRelatorio.erro(sNome, iLinha, f"par com o mesmo ID: {sPersonagemA}")
        if sSinal not in tSinais:
            oRelatorio.erro(sNome, iLinha, f"sinal inválido: {sSinal!r} (use + - 0)")
        if not reAmbiente.fullmatch(sAmbiente):
            oRelatorio.erro(sNome, iLinha, f"ambiente inválido (sem espaços, use _): {sAmbiente!r}")
        elif stAmbientesOk and sAmbiente not in stAmbientesOk:
            oRelatorio.aviso(sNome, iLinha, f"ambiente fora da lista do cabeçalho: {sAmbiente}")
        if not reFilme.fullmatch(sFilme):
            oRelatorio.erro(sNome, iLinha, f"filme inválido: {sFilme!r}")
        elif sFilmeArquivo and sFilme != sFilmeArquivo:
            oRelatorio.erro(sNome, iLinha, f"filme {sFilme} dentro do arquivo de {sFilmeArquivo}")

        # a ordem dos IDs não tem significado (rede não direcionada): normaliza
        sPersonagem1, sPersonagem2 = sorted((sPersonagemA, sPersonagemB))
        if (sPersonagemA, sPersonagemB) != (sPersonagem1, sPersonagem2):
            oRelatorio.aviso(sNome, iLinha, f"IDs fora de ordem alfabética: {sPersonagemA} {sPersonagemB}")

        tChave = (sPersonagem1, sPersonagem2, sSinal, sAmbiente, sTempoAtual)
        cVistos[tChave] += 1
        if cVistos[tChave] == 2:
            oRelatorio.aviso(sNome, iLinha, f"registro idêntico repetido: {sLinha}")

        lRegistros.append({
            "p1": sPersonagem1, "p2": sPersonagem2, "sinal": sSinal, "ambiente": sAmbiente, "filme": sFilme,
            "tempo": sTempoAtual, "segundos": iSegundosAtual, "descricao": sDescricaoAtual,
            "ambiguo": bAmbiguoPendente, "arquivo": sNome, "linha": iLinha,
        })
        bAmbiguoPendente = False

    if not lRegistros:
        oRelatorio.aviso(sNome, 0, "nenhum registro (arquivo ainda vazio?)")
    return lRegistros


def carregar_base(camDados: Path):
    """Lê o dicionário e todos os data/interacoes_filme*.txt.

    Devolve (dicionario, registros, relatorio)."""
    camDados    = Path(camDados)
    oRelatorio  = Relatorio()
    dDicionario = ler_dicionario(camDados / "personagens.txt", oRelatorio)
    lRegistros  = []
    for camArquivo in sorted(camDados.glob("interacoes_filme*.txt")):
        lRegistros += ler_interacoes(camArquivo, dDicionario, oRelatorio)
    return dDicionario, lRegistros, oRelatorio


# ====== CLI ======
def main() -> int:
    camRaiz = Path(__file__).resolve().parent.parent
    dDicionario, lRegistros, oRelatorio = carregar_base(camRaiz / "data")

    for sLinha in oRelatorio.lErros + oRelatorio.lAvisos:
        print(sLinha)

    print("\n== Resumo ==")
    for sFilme in sorted({dRegistro["filme"] for dRegistro in lRegistros}):
        lDoFilme = [dRegistro for dRegistro in lRegistros if dRegistro["filme"] == sFilme]
        stPares  = {(dRegistro["p1"], dRegistro["p2"]) for dRegistro in lDoFilme}
        cSinais  = Counter(dRegistro["sinal"] for dRegistro in lDoFilme)
        print(f"{sFilme}: {len(lDoFilme)} registros | {len(stPares)} pares distintos | "
              f"+:{cSinais['+']}  -:{cSinais['-']}  0:{cSinais['0']}")
    stUsados = {dRegistro["p1"] for dRegistro in lRegistros} | {dRegistro["p2"] for dRegistro in lRegistros}
    lSemUso  = sorted(set(dDicionario) - stUsados)
    print(f"Personagens no dicionário: {len(dDicionario)} | sem nenhum registro: {', '.join(lSemUso) or '-'}")
    print(f"Registros marcados como ambíguos (# REVISAR / # AMBIGUO): {sum(dRegistro['ambiguo'] for dRegistro in lRegistros)}")
    print(f"\n{len(oRelatorio.lErros)} erro(s), {len(oRelatorio.lAvisos)} aviso(s)")
    return 1 if oRelatorio.lErros else 0


if __name__ == "__main__":
    sys.exit(main())
