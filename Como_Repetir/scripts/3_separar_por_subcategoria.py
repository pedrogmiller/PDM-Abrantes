import json, glob, os, sys, shutil
import geopandas as g
# PASSO 3. Um shapefile por subcategoria, em Ordenamento/ e Condicionantes/, com nomes sem acentos.
# No fim escreve "Camadas_sem_elementos_na_area.txt": o que o PDM tem mas não toca na área descarregada.
# Uso: python 3_separar_por_subcategoria.py PDM_<Concelho>.json <pasta camadas_originais> <pasta 1_Shapefiles> [concelho=<nome>]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import municipios
C = municipios.atual(sys.argv)
J, S, O = sys.argv[1], sys.argv[2], sys.argv[3]
shutil.rmtree(O, ignore_errors=True)
d = json.load(open(J, encoding="utf-8")); L = {l['id']: l for l in d['layers']}
def chain(i):
    out = []; l = L[i]
    while l.get('parent') and l['parent'].get('id', -1) >= 0: l = L[l['parent']['id']]; out.append(l['name'].strip())
    return list(reversed(out)) or [L[i]['name'].strip()]
SUF = {'esriGeometryPolyline': ' (linhas)', 'esriGeometryPoint': ' (pontos)'}
presentes = set()
for k in d['data']:
    k = int(k)
    src = glob.glob(f'{S}/{k:03d}_*.shp')
    if not src: continue   # camada ignorada no passo 2 (ex.: cartografia) ou substituída (PIF de Abrantes)
    x = g.read_file(src[0])
    inc = ' - INCOMPLETO' if d['data'][str(k)].get('exceededTransferLimit') else ''
    for pasta, nome, grp in C.separar(k, L[k], chain(k), x, SUF.get(L[k]['geom'], ''), inc):
        folder = os.path.join(O, pasta); os.makedirs(folder, exist_ok=True)
        f = os.path.join(folder, municipios.sem_acentos(nome) + '.shp')   # sem acentos: o Windows estraga-os dentro de zips
        if os.path.exists(f): f = f[:-4] + f' {k}.shp'
        grp.to_file(f, encoding='utf-8'); print(os.path.relpath(f, O), len(grp))
        if 'resumo' in grp.columns: presentes.update(grp['resumo'].dropna().astype(str))

# Camadas e subcategorias sem elementos na área (para não ficar a dúvida "falta ou não existe aqui?")
vazias = [l for l in d['layers'] if l['type'] == 'Feature Layer' and str(l['id']) not in d['data'] and l['id'] not in C.SKIP]
lin = [f'Concelho: {C.NOME}. Área descarregada (EPSG:3763): {d.get("area", "?")}', '',
       'Estas camadas do PDM existem no servidor mas NÃO têm nenhum elemento na área, por isso não geram shapefile:']
lin += [f'  - {" > ".join(chain(l["id"]))} > {l["name"].strip()}' if chain(l['id'])[0] != l['name'].strip() else f'  - {l["name"].strip()}' for l in vazias] or ['  (nenhuma)']
dist = d.get('subcategorias_concelho') or {}
if dist:
    lin += ['', 'Subcategorias que existem noutras zonas do concelho mas não nesta área:']
    for lid, vals in dist.items():
        falta = sorted(v for v in vals if v and v not in presentes)
        if falta: lin += [f'  {L[int(lid)]["name"].strip()}:'] + [f'    - {v}' for v in falta]
open(os.path.join(O, 'Camadas_sem_elementos_na_area.txt'), 'w', encoding='utf-8').write('\n'.join(lin) + '\n')
print(f'{len(vazias)} camadas sem elementos na área: ver Camadas_sem_elementos_na_area.txt')
