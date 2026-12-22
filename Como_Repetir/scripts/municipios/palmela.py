# PALMELA: PDM revisto (Aviso n.º 19743/2026/2, DR 2.ª série n.º 153, 10/08/2026; em vigor desde 11/08/2026).
# Visualizador: https://geoportal.cm-palmela.pt/MuniSIG/Html5Viewer/index.html?viewer=INTER_Ordenamento.Ordenamento
NOME = 'Palmela'
SERVICO = 'https://geoportal.cm-palmela.pt/arcgis/rest/services/PDM2026_vetorial_internet/MapServer'
TITULO = 'PDM Palmela 2026 - regime para implantação de centro electroprodutor renovável (RPDM Aviso 19743/2026 + RJREN DL 166/2008)'
NOTA_LEGENDA = ('Sobreposições: aplica-se sempre o regime mais restritivo. EEM = Estrutura Ecológica Municipal (P1.2); em Palmela a EEM\n'
 'não acrescenta interdições próprias à REN e à RAN (RPDM art. 43.º/4). Os itens com ⚠ foram citados de memória: confirmar antes de usar num processo.')
SKIP = {7}                            # elementos cartográficos (hidrografia de base)
PIF = None                            # a perigosidade de incêndio já vem por classe (Alta / Muito Alta) nas camadas 25 e 41
# Camadas a que o passo 1 pede a lista de subcategorias do concelho inteiro (para saber o que NÃO existe na área)
DISTINTOS = {6: 'resumo', 9: 'resumo', 25: 'resumo', 30: 'resumo', 39: 'resumo', 41: 'resumo', 46: 'resumo'}

import re
from municipios import limpar
_TEMA = {'1.2': 'EEM', '2.1.1': 'REN', '6': 'Rede viaria'}   # onde o "resumo" não diz de que planta é
_SIGLAS = ['REN', 'RAN', 'PRN', 'ZEC', 'ZPE', 'AAIP', 'PNA', 'RNES', 'APPS', 'PGRI', 'RH6', 'PROTAML', 'PROFLVT', 'IP']

def _frase(seg):
    seg = seg.strip()
    if seg == seg.upper() and len(seg) > 4:
        seg = seg[0] + seg[1:].lower()
        for s in _SIGLAS: seg = re.sub(r'\b' + s.lower() + r'\b', s, seg, flags=re.I)
    return seg

# Grupos genéricos que só alongam o nome (a planta já diz de que se trata); o nome completo fica no campo "resumo".
_GRUPOS = ['RECURSOS NATURAIS', 'ÁREAS PARA A SUSTENTABILIDADE DO CICLO HIDROLÓGICO TERRESTRE',
           'ÁREAS DE PREVENÇÃO DE RISCOS NATURAIS', 'ÁREAS DE PROTEÇÃO DO LITORAL']

def nome_subcategoria(nplanta, resumo):
    n = (nplanta or '').strip().rstrip('.')
    partes = [p for p in re.split(r'\s*-\s+|\s+-\s*', resumo or '') if p.strip()]
    if n.startswith('2.') and len(partes) >= 2 and partes[0].strip().upper() in _GRUPOS: partes = partes[1:]
    nome = ' - '.join(_frase(p) for p in partes) or 'Sem designacao'
    tema = _TEMA.get(n)
    return f'P{n} - ' + (tema + ' - ' if tema else '') + nome

def separar(k, camada, cadeia, x, suf, inc):
    """Passo 3. Uma subcategoria por valor do campo "resumo" (o texto da legenda do visualizador)."""
    if 'planta' not in x.columns or 'resumo' not in x.columns:
        yield 'Outros', limpar(camada['name']) + suf + inc, x; return
    for (planta, npl, res), grp in x.groupby(['planta', 'nplanta', 'resumo'], dropna=False):
        yield limpar(str(planta)), limpar(nome_subcategoria(npl, res), 150) + suf + inc, grp

# Tabela de regime (passos 5, 6 e 7). Chave: "Pasta/nome do shapefile sem .shp". Valor: (regime, base, cor, padrão).
# Estão as subcategorias já encontradas num terreno e as mais comuns cujo regime o RPDM diz claramente. Se o passo 5 disser "em falta", acrescenta-as aqui
# (o texto completo da legenda está no campo "resumo" de cada shapefile; o regime confirma-se no RPDM, em Palmela/).
M = {
# ---------- INTERDITO (vermelhos) ----------
'Condicionantes/P2.1.2 - Recursos ecologicos - Rede Natura 2000 - Zona Especial de Conservacao - ZEC Arrabida Espichel':('Interdito','RPDM art. 7.º/3: renováveis interditas na Rede Natura fora do solo urbano (salvo autoconsumo)','#67001f','hatch'),
'Condicionantes/P2.1.2 - Recursos ecologicos - Rede Natura 2000 - Zona Especial de Conservacao - ZEC Estuario do Sado':('Interdito','RPDM art. 7.º/3: renováveis interditas na Rede Natura fora do solo urbano (salvo autoconsumo)','#67001f','hatch'),
'Condicionantes/P2.1.2 - Recursos ecologicos - Rede Natura 2000 - Zona de Protecao Especial - ZPE Estuario do Sado':('Interdito','RPDM art. 7.º/3: renováveis interditas na Rede Natura fora do solo urbano (salvo autoconsumo)','#a50f15','cross'),
'Condicionantes/P2.1.2 - Recursos ecologicos - Rede Natura 2000 - Zona de Protecao Especial - ZPE Estuario do Tejo':('Interdito','RPDM art. 7.º/3: renováveis interditas na Rede Natura fora do solo urbano (salvo autoconsumo)','#a50f15','cross'),
'Condicionantes/P2.1.1 - REN - Areas de Instabilidade de Vertentes':('Interdito','RJREN Anexo II II-f: renováveis não assinaladas como compatíveis em AIV','#d7301f','solid'),
'Condicionantes/P2.1.1 - REN - Areas de Instabilidade de Vertentes, Escarpas e Faixas de Protecao':('Interdito','RJREN Anexo II II-f: renováveis não assinaladas como compatíveis em AIV','#4d0013','solid'),
'Condicionantes/P2.1.2 - Recursos agricolas e florestais - Povoamento de Sobreiros ou Azinheiras':('Interdito','RPDM art. 83.º/9 exclui renováveis em povoamentos de sobreiro; DL 169/2001 (DIUP)','#e7298a','dots'),
'Ordenamento/P1.1 - Solo rustico - Espacos Agricolas e Espacos Florestais - Espacos Agricolas de Conservacao - Tipo 1':('Interdito','RPDM art. 83.º/9 só admite renováveis em AP e FP (leitura a contrario; confirmar com a CM)','#b2182b','solid'),
'Ordenamento/P1.1 - Solo rustico - Espacos Agricolas e Espacos Florestais - Espacos Agricolas de Conservacao - Tipo 2':('Interdito','RPDM art. 83.º/9 só admite renováveis em AP e FP (leitura a contrario; confirmar com a CM)','#ce1256','solid'),
'Ordenamento/P1.1 - Solo rustico - Espacos Agricolas e Espacos Florestais - Espacos Florestais de Conservacao':('Interdito','RPDM art. 83.º/9 só admite renováveis em AP e FP (leitura a contrario; confirmar com a CM)','#fb6a4a','solid'),
# ---------- CONDICIONADO (amarelos) ----------
'Ordenamento/P1.2 - EEM - Ambito Nacional - Reserva Ecologica Nacional':('Condicionado','RPDM art. 43.º/4: na EEM aplica-se o regime da REN (ver tipologias em P2.1.1)','#fff7bc','hatch'),
'Ordenamento/P1.2 - EEM - Ambito Nacional - Reserva Ecologica Nacional - Cursos de Agua - Leitos e Margens (linhas)':('Condicionado','RPDM art. 43.º/4: regime da REN (RJREN Anexo II II-f, comunicação prévia CCDR)','#c9a800','line'),
'Ordenamento/P1.3 - Riscos naturais - Suscetibilidade Sismica Elevada - Geologia desfavoravel':('Condicionado','RPDM art. 13.º/2 b): a CM pode exigir estudos geotécnicos','#e6c200','dots'),
'Condicionantes/P2.1.1 - REN - Areas Estrategicas de Infiltracao e de Protecao e Recarga de Aquiferos':('Condicionado','RJREN Anexo II II-f (comunicação prévia CCDR)','#fff7bc','hatch'),
'Condicionantes/P2.1.1 - REN - Cursos de Agua - Margens':('Condicionado','RJREN Anexo II II-f (comunicação prévia CCDR)','#c9a800','cross'),
'Condicionantes/P2.1.1 - REN - Cursos de agua - Leitos a ceu aberto (linhas)':('Condicionado','RJREN Anexo II II-f (comunicação prévia CCDR)','#c9a800','line'),
'Condicionantes/P2.1.2 - Recursos hidricos - Dominio Hidrico - Margens de Cursos de Agua':('Condicionado','Lei 54/2005 arts. 11.º e 21.º (margem 10 m; título APA)','#ffeda0','solid'),
'Condicionantes/P2.1.2 - Recursos agricolas e florestais - Redes de Defesa da Floresta Contra Incendios - Rede de Faixas de Gestao de Combustivel':('Condicionado','RPDM art. 17.º/2; DL 82/2021 (gestão de combustível; Programa Sub-Regional AML)','#fec44f','solid'),
'Condicionantes/P2.1.3 - Infraestruturas - Estradas e caminhos municipais - Servidao de Estradas e Caminhos Municipais':('Condicionado','RPDM art. 5.º/5 f); servidão non aedificandi (Lei 2110/61 ⚠), parecer da CM','#bf9b00','hatch'),
'Condicionantes/P2.1.3 - Infraestruturas - Estradas e caminhos municipais - Estrada Municipal (linhas)':('Condicionado','RPDM art. 5.º/5 f); servidão non aedificandi (Lei 2110/61 ⚠), parecer da CM','#8c6d00','line'),
'Condicionantes/P2.1.1 - REN - Areas Elevado Risco Erosao Hidrica dos Solos':('Condicionado','RJREN Anexo II II-f (comunicação prévia CCDR)','#e6c200','hatch'),
'Condicionantes/P2.1.2 - Recursos agricolas e florestais - Reserva Agricola Nacional':('Condicionado','DL 73/2009 arts. 22.º/1 d) e 23.º (parecer vinculativo ERRA)','#f0e442','solid'),
'Ordenamento/P1.3 - Riscos mistos - Perigosidade de Incendio Rural - Alta':('Condicionado','RPDM art. 17.º/1; DL 82/2021 arts. 60.º/2 c) (energia excecionada) e 49.º/5 (faixa 100 m)','#ffd92f','solid'),
'Ordenamento/P1.3 - Riscos mistos - Perigosidade de Incendio Rural - Muito Alta':('Condicionado','RPDM art. 17.º/1; DL 82/2021 arts. 60.º/2 c) (energia excecionada) e 49.º/5 (faixa 100 m)','#d4a017','solid'),
'Condicionantes/P2.1.2 - Recursos agricolas e florestais - Perigosidade de Incendio Rural - Alta':('Condicionado','DL 82/2021 arts. 60.º/2 c) (energia excecionada) e 49.º/5 (faixa 100 m)','#ffd92f','solid'),
'Condicionantes/P2.1.2 - Recursos agricolas e florestais - Perigosidade de Incendio Rural - Muito Alta':('Condicionado','DL 82/2021 arts. 60.º/2 c) (energia excecionada) e 49.º/5 (faixa 100 m)','#d4a017','solid'),
# ---------- PERMITIDO (verdes) ----------
'Ordenamento/P1.1 - Solo rustico - Espacos Agricolas e Espacos Florestais - Espacos Agricolas de Producao':('Permitido','RPDM art. 83.º/9: renováveis admitidas em AP, após ponderação da CM (paisagem), exceto povoamentos de sobreiro','#74c476','solid'),
'Ordenamento/P1.1 - Solo rustico - Espacos Agricolas e Espacos Florestais - Espacos Florestais de Producao':('Permitido','RPDM art. 83.º/9: renováveis admitidas em FP, após ponderação da CM (paisagem), exceto povoamentos de sobreiro','#31a354','solid'),
# ---------- INFORMATIVO (cinzentos) ----------
'Complementar/P6 - Rede viaria - Vias de Gestao Municipal (linhas)':('Informativo','Planta complementar (sem efeito regulamentar)','#737373','line'),
'Complementar/P6 - Rede viaria - Classificacao PRN 2000 - Estradas e caminhos municipais - Estrada Municipal (linhas)':('Informativo','Planta complementar (sem efeito regulamentar)','#969696','line'),
}
