# Um módulo por concelho (abrantes.py, palmela.py, ...). Cada um diz onde está o PDM,
# como se dividem as camadas em subcategorias e qual o regime de cada subcategoria.
# Para acrescentar um concelho: copia palmela.py, muda os dados e acrescenta-o a CONCELHOS.
import importlib, re, unicodedata
CONCELHOS = ['abrantes', 'palmela']

def carregar(nome):
    nome = sem_acentos(nome).lower()
    if nome not in CONCELHOS:
        raise SystemExit(f'Concelho "{nome}" ainda não está preparado. Concelhos disponíveis: {", ".join(CONCELHOS)}')
    return importlib.import_module(f'municipios.{nome}')

def do_json(d, caminho=''):
    """Concelho de um JSON do passo 1: campo "municipio"; os JSON antigos (sem o campo) são de Abrantes."""
    if d.get('municipio'): return d['municipio']
    for c in CONCELHOS:
        if c in sem_acentos(caminho).lower(): return c
    return 'abrantes'

def sem_acentos(t):
    return unicodedata.normalize('NFKD', t).encode('ascii', 'ignore').decode()

def limpar(s, n=100):
    s = re.sub(r'[\\/:*?"<>|]+', ' ', s); return re.sub(r'\s+', ' ', s).strip()[:n].strip()

def atual(argv):
    """Concelho para os passos 2 a 7: argumento concelho=<nome> (tirado do argv), senão a variável PDM_CONCELHO, senão Abrantes."""
    import os
    for a in list(argv):
        if a.lower().startswith('concelho='):
            argv.remove(a); return carregar(a.split('=', 1)[1])
    return carregar(os.environ.get('PDM_CONCELHO') or 'abrantes')
