import json, re, sys, os, unicodedata
import geopandas as gpd
from shapely.geometry import Polygon, MultiPolygon, LineString, MultiLineString, Point, LinearRing
# PASSO 2. Converte os JSON do servidor em shapefiles (um por camada).
# Uso: python 2_json_para_shapefiles.py PDM_<Concelho>.json <pasta camadas_originais> [PIF_Abrantes.json] [concelho=<nome>]
# (o PIF_Abrantes.json só é preciso para dados antigos; o 1_extrair_tudo.js já traz a PIF completa)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import municipios
C = municipios.atual(sys.argv)
src, outdir = sys.argv[1], sys.argv[2]
pif = sys.argv[3] if len(sys.argv) > 3 else None
os.makedirs(outdir, exist_ok=True)
d = json.load(open(src, encoding="utf-8"))
L = {l['id']: l for l in d['layers']}
SKIP = C.SKIP  # cartografia / limites administrativos
def poly(rings):
    outers, holes = [], []
    for r in rings:
        if len(r) < 4: continue
        lr = LinearRing(r)
        (holes if lr.is_ccw else outers).append(r)
    ps = [Polygon(o) for o in outers]
    for h in holes:
        hp = Polygon(h)
        for i, p in enumerate(ps):
            if p.contains(hp.representative_point()):
                ps[i] = Polygon(p.exterior.coords, list(map(lambda x: x.coords, p.interiors)) + [h]); break
    ps = [p.buffer(0) if not p.is_valid else p for p in ps]
    return ps[0] if len(ps) == 1 else MultiPolygon([g for p in ps for g in (p.geoms if hasattr(p, 'geoms') else [p])])
def geom(g):
    if 'rings' in g: return poly(g['rings'])
    if 'paths' in g:
        p = g['paths']; return LineString(p[0]) if len(p) == 1 else MultiLineString(p)
    return Point(g['x'], g['y'])
def slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    return re.sub(r'[^A-Za-z0-9]+', '_', s).strip('_')[:50]
def campo(s):
    # nomes de campo do shapefile: máx. 10 bytes; sem acentos para o GDAL não cortar um carácter a meio
    return re.sub(r'[^A-Za-z0-9_]', '_', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode())[:10]
def atributos(at):
    a = {}
    for kk, vv in at.items():
        if 'Shape' in kk or 'SHAPE' in kk: continue
        c, n = campo(kk), 1
        while c in a: c = campo(kk)[:9 - len(str(n))] + '_' + str(n); n += 1
        a[c] = vv
    return a
for k, v in d['data'].items():
    k = int(k)
    if k in SKIP: continue
    l = L[k]
    rows, geoms = [], []
    for f in v['features']:
        if not f.get('geometry'): continue
        geoms.append(geom(f['geometry']))
        rows.append(atributos(f['attributes']))
    g = gpd.GeoDataFrame(rows, geometry=geoms, crs=3763)
    g['camada'] = l['name'][:254]
    name = f"{k:03d}_{slug(l['name'])}"
    g.to_file(f"{outdir}/{name}.shp", encoding='utf-8')
    print(name, len(g), '(INCOMPLETO)' if v.get('exceededTransferLimit') else '')

# Perigosidade de incêndio completa vinda de ficheiro à parte (substitui as camadas 089/145 cortadas)
import glob
if pif:
  for f in glob.glob(f"{outdir}/089_*")+glob.glob(f"{outdir}/145_*"): os.remove(f)
  P = json.load(open(pif, encoding="utf-8"))
  rows = [atributos(f['attributes']) for f in P['features']]
  G = gpd.GeoDataFrame(rows, geometry=[poly(f['geometry']['rings']) for f in P['features']], crs=3763)
  G.to_file(f"{outdir}/145_PIF_Abrantes_2025.shp", encoding='utf-8')
  print('145_PIF_Abrantes_2025', len(G), 'completa')
