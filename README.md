# PDM por concelho, em shapefiles

Planos Diretores Municipais em shapefiles editáveis, com cada subcategoria classificada como **interdita, condicionada ou permitida** para a implantação de uma infraestrutura de produção de energia renovável (eólico, solar), segundo o Regulamento do PDM, o RJREN e a legislação setorial. Um concelho por pasta; os scripts são os mesmos para todos.

Fonte: os serviços ArcGIS dos visualizadores das Câmaras (polígonos originais, não vectorização de imagens). Coordenadas: **EPSG:3763 (PT-TM06/ETRS89)**.

## Concelhos

| Concelho | PDM | Visualizador | Pasta |
|---|---|---|---|
| Abrantes | PDM 2026, Aviso n.º 23477/2026/2 | [MuniSIG Abrantes](https://sig.cm-abrantes.pt) | [Abrantes/](Abrantes/) (Herdade da Lampreia / Amarvento) |
| Palmela | PDM revisto, Aviso n.º 19743/2026/2 (em vigor desde 11/08/2026) | [MuniSIG Palmela, Ordenamento](https://geoportal.cm-palmela.pt/MuniSIG/Html5Viewer/index.html?viewer=INTER_Ordenamento.Ordenamento) | [Palmela/](Palmela/) |

## Como proceder para qualquer terreno num destes concelhos

Não é preciso programar. Guia com todos os cliques e erros comuns: **[Como_Repetir/](Como_Repetir/)**.

1. **Uma vez só:** instala o **VS Code** **e** o **Python 3.12** (os dois, pelo Company Portal ou pela Microsoft Store; o VS Code não traz Python) e faz download deste repositório (**Code > Download ZIP**). No terminal do VS Code, `python --version` deve responder `Python 3.12`.
2. **No browser:** abre o visualizador do PDM da Câmara (tabela acima), **liga as layers do PDM** (desliga o ortofotomapa) e **localiza o terreno**, enquadrando-o no ecrã com a margem que quiseres. F12 > Console > cola `Como_Repetir/scripts/1_extrair_tudo.js` (podes arrastar o ficheiro para a Console; da primeira vez o browser pede que escrevas `allow pasting`). O script reconhece o concelho pelo endereço do site. Quando terminar, sai um download automático `PDM_<Concelho>.json`.
3. **No computador:** põe o `PDM_<Concelho>.json` na pasta `Como_Repetir/scripts/`. Se quiseres a análise de um prédio, põe lá também o ficheiro do prédio com o nome `predio.geojson` (servem também `.shp`, `.kml`, `.kmz` ou `.gpkg`, em qualquer sistema de coordenadas). Depois faz duplo clique em `Como_Repetir/PROCESSAR.bat` (ou, no VS Code, `python scripts/processar.py`).
4. Sai uma pasta `resultado_PDM_<Concelho>` com os shapefiles coloridos, o KMZ, a legenda e a lista das camadas que não têm elementos na área. Se houver prédio, também a tabela **`Cruzamento_predio_PDM.csv`** (abre no Excel): cada subcategoria que toca o prédio, com regime, artigo, área em m² e % do prédio, e comprimento das linhas (ex. cursos de água).

> O regime (interdito/condicionado/permitido) é para **centrais solares e eólicas**. Para outro uso, por exemplo um **BESS autónomo**, tem de ser revisto: ver a nota no README do concelho.

## O que há em cada pasta de concelho

| Pasta | Para quê |
|---|---|
| **`1_Shapefiles/`** | **O resultado principal.** Um shapefile por subcategoria, em `Ordenamento/` e `Condicionantes/` (e `Complementar/`, se houver), já com cores (`.qml`, o QGIS aplica sozinho) e campos `REGIME` e `BASE` (artigo). O ficheiro `Camadas_sem_elementos_na_area.txt` diz o que o PDM tem mas não toca na área: assim sabes se uma camada "falta" ou simplesmente não existe ali. |
| `2_Google_Earth/` | O mesmo num KMZ com cores, organizado por regime (o Google Earth ignora os `.qml`). |
| `3_Legenda_e_Regras/` | Legenda e matriz de regime com os artigos. |
| `_tecnico/` | Para validar ou refazer: camadas tal como vieram do servidor e JSON originais. |
| `RPDM_*.pdf` | O Regulamento do PDM desse concelho. |

As leis comuns a todos os concelhos (RJREN, RAN, Domínio Público Hídrico, sobreiro, oliveiras, SGIFR) estão em [`Bibliografia/`](Bibliografia/).

## Cores

- **Vermelhos = interdito.** **Amarelos = condicionado** (ultrapassável com título, parecer, DIUP ou comunicação prévia). Verdes = permitido. Cinzentos = informativo.
- Onde as camadas se sobrepõem, vale a mais restritiva.
- A classificação de cada concelho está em `Como_Repetir/scripts/municipios/<concelho>.py`, com o artigo que a justifica.

## Acrescentar um concelho
Ver o fim de [Como_Repetir/README.md](Como_Repetir/README.md#acrescentar-um-concelho).

## Limitações
- Só o PDM. Rede Natura, servidões aeronáuticas e outras restrições fora do PDM só entram se o próprio PDM as cartografar.
- Os polígonos são inteiros (não recortados pela área pedida).
- Leituras marcadas com ⚠ foram citadas de memória: confirmar antes de usar num processo. As limitações próprias de cada concelho estão no README da pasta dele.
