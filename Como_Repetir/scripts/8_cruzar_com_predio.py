# PASSO 8 (opcional). Cruza o prédio (ou prédios) com os shapefiles do PDM e diz, para cada subcategoria,
# quanto do prédio ela ocupa e com que regime.
# Uso: python 8_cruzar_com_predio.py <pasta 1_Shapefiles> <ficheiro do prédio> <saída .csv> [concelho=<nome>]
# O ficheiro do prédio pode ser .geojson, .shp, .kml, .kmz ou .gpkg, em qualquer sistema de coordenadas
# (é convertido para EPSG:3763). Se tiver vários polígonos, são tratados como um só terreno.
import geopandas as g, os, sys, warnings
warnings.filterwarnings('ignore')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import municipios
C = municipios.atual(sys.argv); M = C.M
args = [a for a in sys.argv[1:] if not a.startswith('concelho=')]
R, P, OUT = args[0], args[1], args[2]

def ler(p):
    if p.lower().endswith('.kmz'):
        import zipfile, tempfile
        d = tempfile.mkdtemp(); zipfile.ZipFile(p).extractall(d)
        p = next(os.path.join(r, f) for r, _, fs in os.walk(d) for f in fs if f.lower().endswith('.kml'))
    gdf = g.read_file(p)
    if gdf.crs is None: gdf = gdf.set_crs(4326 if p.lower().endswith(('.kml', '.geojson', '.json')) else 3763)
    return gdf.to_crs(3763)

pr = ler(P)
pr = pr[pr.geometry.type.isin(['Polygon', 'MultiPolygon'])]
if pr.empty: sys.exit('O ficheiro do prédio não tem polígonos.')
geo = pr.geometry.union_all() if hasattr(pr.geometry, 'union_all') else pr.geometry.unary_union
A = geo.area
ORDEM = {'Interdito': 0, 'Condicionado': 1, 'Permitido': 2, 'Informativo': 3}
linhas = []
for root, _, fs in os.walk(R):
    for f in fs:
        if not f.endswith('.shp'): continue
        k = os.path.relpath(os.path.join(root, f[:-4]), R)
        s = g.read_file(os.path.join(root, f))
        if s.crs is None: s = s.set_crs(3763)
        s = s.to_crs(3763)
        s = s[s.intersects(geo)]
        if s.empty: continue
        reg, base = (M[k][0], M[k][1]) if k in M else ('Sem regime', '')
        inter = s.geometry.intersection(geo)
        tipo = s.geometry.type.iloc[0]
        if 'Polygon' in tipo:
            u = inter.union_all() if hasattr(inter, 'union_all') else inter.unary_union
            area, comp = u.area, 0.0
        elif 'Line' in tipo:
            area, comp = 0.0, inter.length.sum()
        else:
            area, comp = 0.0, 0.0
        linhas.append((ORDEM.get(reg, 9), k.replace(os.sep, ' / '), reg, base, area, comp, len(s)))
linhas.sort()
def n(x, d=0): return f'{x:,.{d}f}'.replace(',', ' ').replace('.', ',')
with open(OUT, 'w', encoding='utf-8-sig') as fh:
    fh.write(f'Prédio;{os.path.basename(P)};Área (m²);{n(A)}\n\n')
    fh.write('Subcategoria;Regime;Base legal;Área no prédio (m²);% do prédio;Comprimento no prédio (m);N.º elementos\n')
    for _, k, reg, base, area, comp, nn in linhas:
        fh.write(f'{k};{reg};{base};{n(area) if area else ""};{n(100*area/A, 1) if area else ""};{n(comp) if comp else ""};{nn}\n')
print(f'Prédio: {n(A)} m². Subcategorias que o tocam: {len(linhas)}')
for _, k, reg, base, area, comp, nn in linhas:
    q = f'{100*area/A:.0f}%' if area else (f'{comp:.0f} m' if comp else 'ponto')
    print(f'  {reg:<12} {q:>6}  {k}')
if not linhas: print('  Nenhuma. Confirma que o prédio está dentro da área descarregada no passo 1.')
print('Tabela:', OUT)
print('Atenção: o regime é para centrais renováveis (solar, eólica). Para outros usos (ex. BESS) tem de ser revisto.')
