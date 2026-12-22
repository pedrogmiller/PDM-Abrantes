# Como repetir para outro terreno (Abrantes, Palmela, ...)

Não é preciso saber programar. Depois da preparação, são dois passos: um no browser e outro no computador.

## Preparação (uma vez só)
Num computador da empresa normalmente não se pode instalar programas "a cru". Usa o que a empresa disponibiliza:

1. **Python 3.12** (obrigatório; o VS Code sozinho **não** traz Python e sem ele o *Select Interpreter* fica vazio), por uma destas vias (sem precisar de administrador):
   - **Microsoft Store:** procura "Python 3.12" (editor: Python Software Foundation) > Obter; ou
   - **Company Portal / Microsoft Store > Visual Studio Code.** Abre o VS Code > ícone dos quadrados à esquerda (Extensions) > instala **Python** (da Microsoft). Se o Python ainda não existir, o VS Code avisa e abre a Microsoft Store para o instalar.
2. **Este repositório:** botão verde **Code > Download ZIP** e descompacta numa pasta tua (por exemplo Documentos).

Para confirmar que o Python ficou instalado: abre o VS Code > menu **Terminal > New Terminal**, escreve `python --version` e Enter. Deve aparecer `Python 3.x`.

## Passo 1. No browser (Chrome ou Edge): localizar o terreno e descarregar o PDM
1. Abre o visualizador do PDM da Câmara (endereços na tabela do [README principal](../README.md#concelhos)). Liga o **PDM** (com Ordenamento e Condicionantes): em Abrantes está em **Layers > Planos de Ordenamento do Território > PDM 2026**; em Palmela o visualizador *Ordenamento* já abre com o PDM. Desliga o **ortofotomapa** e outras camadas pesadas: não entram no download e o mapa fica mais rápido.
   - Não é preciso escolher subcategorias: o script descarrega **todas** as camadas do PDM 2026, ligadas ou não. O PDM tem de estar ligado só para o script conseguir ler o token e a área do mapa. O script reconhece o concelho pelo endereço do site; noutro site avisa e não faz nada.
2. **Localiza o terreno a analisar** (pesquisa por morada/freguesia ou navega no mapa) e faz zoom até ele **ocupar o ecrã, com a margem que quiseres à volta** (por exemplo 200 m). O que estiver visível é a área que vai ser descarregada. Faz isto **depois** de ligar as camadas: cada movimento do mapa gera um pedido novo, e o script usa o último, que é o da vista final.
   - 💡 **Dica:** se mudares alguma camada depois de enquadrar, ou se passar muito tempo (o token expira), faz um pequeno zoom antes de colar o script.
3. Carrega em **F12** e, no painel que abre, vai ao separador **Console**.
4. Abre `scripts/1_extrair_tudo.js` com o Bloco de Notas, seleciona tudo (Ctrl+A) e copia (Ctrl+C).
5. **Só da primeira vez:** o browser não deixa colar na Console e mostra um aviso a pedir que escrevas `allow pasting` (escreve exatamente a frase que o aviso mostrar). Escreve-a à mão na Console, carrega Enter, e depois cola outra vez.
6. Cola na Console (Ctrl+V) e carrega Enter.
7. Se aparecer a vermelho **"Com o cursor do rato, mexe ligeiramente o mapa…"**, arrasta um pouco o mapa. Se as janelas seguintes vierem vazias, preenche-as com o `token` e o `bbox` do Network (ver abaixo).
8. Aparecem duas janelas, normalmente já preenchidas: o **token** e a **área visível**. Carrega OK nas duas.
9. Espera pela linha `FEITO` (alguns minutos). O ficheiro `PDM_<Concelho>.json` (por exemplo `PDM_Palmela.json`) fica nas Transferências.

**Se a janela do token vier vazia:** separador **Network** do mesmo painel, faz um pequeno zoom no mapa, clica num pedido `export?...` > separador **Payload** > copia o valor de **`token`** e cola-o na janela.
**Se a janela da área vier vazia** (ou quiseres uma área exata): escreve `xmin,ymin,xmax,ymax` em EPSG:3763. No QGIS tiras isto da extensão dos prédios com um buffer (Propriedades da camada > Informação). Exemplo (Amarvento): `12237,-28202,16397,-25509`.

## Passo 2. No computador: gerar os shapefiles
**Opção A, duplo clique:** abre a pasta `Como_Repetir` e faz duplo clique em `PROCESSAR.bat`.

**Opção B, pelo VS Code** (se o `.bat` estiver bloqueado):
1. VS Code > **File > Open Folder** > escolhe a pasta `Como_Repetir`.
2. Só da primeira vez:
   - **Restricted Mode:** na barra em cima clica em **Restricted Mode > Trust** (ou "Yes, I trust the authors"). Sem isto o VS Code não corre nada.
   - **Python interpreter:** Ctrl+Shift+P > escreve `Python: Select Interpreter` > escolhe o **Python 3.12**. Se a lista só mostrar *Enter Interpreter Path* / *Browse*, o Python não está instalado: fecha o VS Code, instala **Python 3.12** pela Microsoft Store ou Company Portal, volta a abrir o VS Code e repete. (Para confirmar, no terminal do VS Code escreve `python --version`: se abrir a Store ou der erro, falta instalar.)
   - As bibliotecas (geopandas, matplotlib) instalam-se sozinhas da primeira vez que corres o script, o que pode demorar uns minutos. Se falhar, em **Terminal > New Terminal** escreve `python -m pip install geopandas matplotlib`.
3. No terminal escreve `python scripts/processar.py` e Enter (ou abre `scripts/processar.py` e carrega no **▶**).

**Para cruzar com um prédio (opcional):** põe o ficheiro do prédio ao lado do `PDM_*.json` (ou na pasta `scripts`) com um nome que comece por `predio` ou `terreno`, por exemplo `predio.geojson`. Serve `.geojson` (o que o BUPi/cadastro exporta), `.shp`, `.kml`, `.kmz` ou `.gpkg`, em qualquer sistema de coordenadas. O script faz então a tabela `Cruzamento_predio_PDM.csv`. Sem ficheiro, este passo é saltado.

O script procura o `PDM_*.json` mais recente na pasta `scripts`, em `Como_Repetir` e nas Transferências (se quiseres ter a certeza, copia-o para `scripts`). Se não o encontrar, abre uma janela para o escolheres. Lê o concelho de dentro do ficheiro, gera tudo sozinho e abre a pasta `resultado_PDM_<Concelho>`, ao lado do ficheiro:

| Pasta / ficheiro | O que é |
|---|---|
| `1_Shapefiles/` | Um shapefile por subcategoria, já com cores no QGIS |
| `1_Shapefiles/Camadas_sem_elementos_na_area.txt` | As camadas e subcategorias do PDM que **não** têm elementos na área (por isso não há ficheiro delas) |
| `2_Google_Earth/PDM_regime.kmz` | O mesmo para o Google Earth |
| `Legenda_regime.png` | Legenda |
| `Cruzamento_predio_PDM.csv` | Só se houver ficheiro do prédio: cada subcategoria que toca o prédio, com regime, base legal, área (m² e %) e comprimento das linhas. Abre no Excel. O regime é para centrais solares/eólicas: para outro uso (ex. BESS) tem de ser revisto |
| `_tecnico/camadas_originais/` | As camadas tal como vieram do servidor (para validar) |

A primeira vez demora mais (instala o que precisa). No Mac usa `PROCESSAR.command`.

## Se aparecer `em falta [...]`
O terreno novo tem subcategorias que ainda não apareceram em nenhum terreno desse concelho e que ainda não têm regime (interdito, condicionado, permitido). Ficam sem cor. Abre `scripts/municipios/<concelho>.py` (ex.: `palmela.py`) com o Bloco de Notas, copia uma linha parecida da tabela `M`, muda o nome, o regime, o artigo e a cor (confirma o regime no Regulamento, que está na pasta do concelho, e nas leis de `Bibliografia/`) e corre o Passo 2 de novo.

## Problemas comuns
| Mensagem | O que fazer |
|---|---|
| A Console não deixa colar | Escreve à mão a frase que o aviso pede (`allow pasting`), Enter, e cola de novo |
| `Invalid Token` ou `Token expirado` | O token expira. Faz zoom no mapa (gera um token novo) e cola o script de novo |
| "O Windows protegeu o computador" | Clica em **Mais informações > Executar mesmo assim** (aparece por o ficheiro vir da internet) |
| Select Interpreter só mostra *Enter Interpreter Path* | Python não instalado: instala Python 3.12 pela Microsoft Store / Company Portal e reabre o VS Code |
| `ModuleNotFoundError: No module named 'geopandas'` | Faltam bibliotecas: corre de novo a versão atual do `processar.py` (instala-as sozinho) ou `python -m pip install geopandas matplotlib` |
| `Falta o Python` | Instala o Python pela Microsoft Store ou pelo VS Code (ver Preparação) |
| `pip` falha ou demora muito (rede da empresa) | Pede à IT que libere `pypi.org` ou que instale `geopandas` e `matplotlib` |
| Uma camada aparece como `INCOMPLETA` | A área é demasiado grande. Divide-a em duas |
| Cores aleatórias no Google Earth | Usa o KMZ, não os shapefiles |

## Para quem programa
`PROCESSAR.bat` chama `scripts/processar.py`, que corre os passos 2 a 7 (cada script pode ser corrido sozinho; o uso está na primeira linha de cada um):
`2_json_para_shapefiles` > `3_separar_por_subcategoria` > `4_generalizar_PIF` (só Abrantes; manchas < 500 m² absorvidas pela vizinha) > `5_aplicar_cores` (campos REGIME/BASE + .qml) > `6_gerar_kmz_google_earth` > `7_gerar_legenda` > `8_cruzar_com_predio` (só se houver `predio.*`/`terreno.*`). O que muda de concelho para concelho está em `scripts/municipios/<concelho>.py`: endereço do serviço, camadas a ignorar, como se divide cada camada em subcategorias (`separar`) e a tabela de regime (`M`). Cada passo aceita `concelho=<nome>` no fim; o `processar.py` lê o concelho do JSON.

## Acrescentar um concelho
1. Confirma que o visualizador da Câmara tem o PDM **em vetor** (um serviço `MapServer` com camadas de polígonos, não só imagens). Sem isso este método não serve.
2. Em `scripts/1_extrair_tudo.js`, acrescenta uma linha a `CONCELHOS` com o endereço do site, o endereço do serviço e o nome do serviço.
3. Copia `scripts/municipios/palmela.py` para `scripts/municipios/<concelho>.py`, muda o nome, o serviço, as camadas a ignorar e a função `separar` (o campo que tem o nome da subcategoria) e esvazia a tabela `M`.
4. Acrescenta o nome a `CONCELHOS` em `scripts/municipios/__init__.py`.
5. Corre os dois passos para um terreno; o passo 5 diz que subcategorias estão `em falta` na tabela `M`. Preenche-as com o regulamento à frente.
6. Cria a pasta do concelho com o resultado e o regulamento em PDF, e uma linha na tabela do README principal.
