# Redes de interação entre personagens: Minha Mãe é uma Peça (Trilogia)

Trabalho da disciplina **45RPE – Resolução de Problemas com Estruturas de Dados**
(UDESC, Engenharia de Software, Prof. Marcelo de Souza).

## Discentes
- Matheus Fernandes Crippa
- Otavio Ferraz do Bonfim

## Obra
Trilogia *Minha Mãe é uma Peça* (filmes 1, 2 e 3), assistida na Globoplay. Todos os
tempos (`HH:MM:SS`) se referem ao player da Globoplay. Os filmes **não** fazem parte do
repositório, apenas as anotações. A justificativa de originalidade está em
[`docs/ineditismo.md`](docs/ineditismo.md).

## Estrutura
```
├── README.md
├── requirements.txt
├── analise_redes.ipynb        # notebook único com as análises
├── data/
│   ├── personagens.txt        # dicionário: ID;nome_canonico;papel;filmes;
│   ├── interacoes_filme1.txt
│   ├── interacoes_filme2.txt
│   └── interacoes_filme3.txt
├── docs/
│   ├── manual_anotacao.txt    # critérios de anotação
│   └── ineditismo.md          # pesquisa de originalidade
└── src/
    └── validar_base.py        # leitura e validação da base (linha de comando)
```

## Formato das anotações
Cada registro é uma linha com **5 campos** separados por espaço:

    personagem1 personagem2 sinal ambiente filme

- `personagem1`, `personagem2`: IDs do dicionário (ordem alfabética; a ordem não indica direção)
- `sinal`: `+` (positivo), `-` (negativo) ou `0` (neutro)
- `ambiente`: local da cena, sem espaços (usa `_`)
- `filme`: `F1`, `F2` ou `F3`

O **tempo** (`HH:MM:SS` na Globoplay) e a descrição do evento ficam no comentário que
antecede o registro, para localizar a cena na obra:

    # 00:08:56 | Herminia e Juliano falam sobre esquecer o remedio de asma
    DonaHerminia Juliano + Telefone F1

Os critérios completos (o que é uma interação, quando começa e termina, como definir o
sinal etc.) estão em [`docs/manual_anotacao.txt`](docs/manual_anotacao.txt).

## Como executar
```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python src/validar_base.py         # valida a base (deve terminar com 0 erros)
jupyter notebook analise_redes.ipynb
```
O notebook lê os arquivos de `data/` por caminho relativo (rode-o a partir da raiz do
repositório ou da pasta que contém `data/`; se os `.txt` estiverem na mesma pasta do notebook, ele
também os encontra) e não depende de arquivos externos. Antes de
entregar: **Kernel > Restart & Run All**.

## Referências
Formato ABNT NBR 6023. Links conferidos em 30 nov. 2026. As mesmas referências teóricas estão na seção 10
do notebook, e o contexto de cada estudo sobre a obra está em [`docs/ineditismo.md`](docs/ineditismo.md).

### Fundamentação teórica e metodológica
- AGARWAL, Apoorv; BALASUBRAMANIAN, Sriramkumar; ZHENG, Jiehan; DASH, Sarthak. Parsing screenplays for extracting social networks from movies. *In*: WORKSHOP ON COMPUTATIONAL LINGUISTICS FOR LITERATURE, 3., 2014, Gothenburg. **Proceedings** [...]. Gothenburg: Association for Computational Linguistics, 2014. p. 50–58. DOI: https://doi.org/10.3115/v1/W14-0907.
- AGARWAL, Apoorv; CORVALAN, Augusto; JENSEN, Jacob; RAMBOW, Owen. Social network analysis of Alice in Wonderland. *In*: NAACL-HLT 2012 WORKSHOP ON COMPUTATIONAL LINGUISTICS FOR LITERATURE, 2012, Montréal. **Proceedings** [...]. Montréal: Association for Computational Linguistics, 2012. p. 88–96. Disponível em: https://aclanthology.org/W12-2513/.
- BLONDEL, Vincent D.; GUILLAUME, Jean-Loup; LAMBIOTTE, Renaud; LEFEBVRE, Etienne. Fast unfolding of communities in large networks. **Journal of Statistical Mechanics: Theory and Experiment**, v. 2008, n. 10, P10008, 2008. DOI: https://doi.org/10.1088/1742-5468/2008/10/P10008.
- CARTWRIGHT, Dorwin; HARARY, Frank. Structural balance: a generalization of Heider's theory. **Psychological Review**, v. 63, n. 5, p. 277–293, 1956. DOI: https://doi.org/10.1037/h0046049.
- HAGBERG, Aric A.; SCHULT, Daniel A.; SWART, Pieter J. Exploring network structure, dynamics, and function using NetworkX. *In*: PYTHON IN SCIENCE CONFERENCE (SciPy 2008), 7., 2008, Pasadena. **Proceedings** [...]. Pasadena, 2008. p. 11–15. DOI: https://doi.org/10.25080/TCWV9851.
- LABATUT, Vincent; BOST, Xavier. Extraction and analysis of fictional character networks: a survey. **ACM Computing Surveys**, v. 52, n. 5, art. 89, p. 1–40, 2019. DOI: https://doi.org/10.1145/3344548.
- SILVA, Mariana O.; OLIVEIRA, Gabriel P.; MORO, Mirella M. Analyzing character networks in Portuguese-language literary works. *In*: BRASNAM, 2023. **Anais** [...]. Porto Alegre: Sociedade Brasileira de Computação, 2023. Disponível em: https://sol.sbc.org.br/index.php/brasnam/article/view/24792.

### Estudos sobre a trilogia (outras perspectivas)
- ALMEIDA, Saionara Vitória de; QUADRADO, Raquel Pereira. Claquete: cena da família contemporânea apresentada nos filmes "Minha mãe é uma peça" e "Minha mãe é uma peça 2". **RELACult – Revista Latino-Americana de Estudos em Cultura e Sociedade**, v. 4, e766, 2018. DOI: https://doi.org/10.23899/relacult.v4i0.766. Versão republicada em: **Diversidade e Educação**, v. 9, n. 1, p. 563–591, 2021. DOI: https://doi.org/10.14295/de.v9i1.13007.
- AMORIM, Alberto Alves de; MACÊDO, Tainara Silva; SOUZA, Thaline Cristina de Freitas; FORNARI, Viviane Eloíza. Reflexões sobre o excesso de preocupação da mulher com o seu papel de mãe. **Revista de Pesquisa e Prática em Psicologia**, v. 1, n. 4, 2021. Disponível em: https://ojs.sites.ufsc.br/index.php/rppp/article/view/5455.
- EDUARDO, Ane Caroline de Oliveira. **Gordofobia e humor no cinema**: estudo de caso da personagem Marcelina na saga "Minha Mãe é uma Peça". 2024. Trabalho de Conclusão de Curso (Bacharelado em Comunicação Social – Publicidade e Propaganda) – Escola de Comunicação, Universidade Federal do Rio de Janeiro, Rio de Janeiro, 2024. Disponível em: https://pantheon.ufrj.br/handle/11422/27268.
- MENDONÇA, Leticia Silva; SOUSA, Hyvana Layssa Rodrigues de; FERREIRA, Raquel Marques Carriço. Discursos políticos na pandemia do Brasil: repercussão sobre o falecimento do ator Paulo Gustavo no Twitter. **Ação Midiática – Estudos em Comunicação, Sociedade e Cultura**, v. 25, n. 1, 2023. DOI: https://doi.org/10.5380/am.v25i1.82222.
- SAITER, Lorena Sathler da Rocha *et al.* Uma análise da representação social da mulher na trilogia "Minha Mãe é uma Peça". **Revista Esfera Acadêmica Humanas**, v. 8, n. 2, 2023. Disponível em: https://multivix.edu.br/wp-content/uploads/2024/11/REVISTA_ESFERA_HUMANAS_V08_N02_ARTIGO10.pdf.

## Status
- [x] Obra aprovada pelo docente
- [x] Filmes 1, 2 e 3 anotados
- [x] Script de validação
- [x] Esqueleto do notebook com as análises
- [x] Pendências de conferência da base resolvidas (ver seção 11 do manual)
- [x] Pesquisa de ineditismo registrada (`docs/ineditismo.md`; Google Scholar e CAPES ainda podem ser consultados)
- [x] Interpretações e conclusões escritas no notebook
- [ ] Apresentação oral (03/12)
