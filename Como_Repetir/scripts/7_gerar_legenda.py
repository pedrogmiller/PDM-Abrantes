# PASSO 7. Legenda PNG a partir de regimes.py.
# Uso: python 7_gerar_legenda.py <saida.png> [concelho=<nome>]
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import municipios
C = municipios.atual(sys.argv); M = C.M
# Com pasta=<1_Shapefiles> só entram na legenda as subcategorias que existem nessa pasta.
pasta=next((a.split('=',1)[1] for a in sys.argv if a.startswith('pasta=')),None)
if pasta: M={k:v for k,v in M.items() if os.path.exists(os.path.join(pasta,k+'.shp'))}
hat={'hatch':'///','cross':'xx','dots':'..','solid':None}
rows=[]
for r in ['Interdito','Condicionado','Permitido','Informativo']:
    lr=[('L',k,v) for k,v in M.items() if v[0]==r]
    if lr: rows.append(('H',r)); rows+=lr
fig,ax=plt.subplots(figsize=(11,0.36*len(rows)+1.2)); ax.set_xlim(0,10); ax.set_ylim(-len(rows)-2,1); ax.axis('off')
ax.text(0,1,C.TITULO,fontsize=10,weight='bold',va='center')
for i,row in enumerate(rows):
    y=-i-0.3
    if row[0]=='H': ax.text(0,y,row[1].upper(),fontsize=10,weight='bold',va='center'); continue
    k,(reg,base,c,p)=row[1],row[2]
    if p=='line': ax.plot([0.1,0.6],[y,y],color=c,lw=2.5)
    elif p=='point': ax.plot(0.35,y,'o',color=c,ms=7)
    else: ax.add_patch(Rectangle((0.1,y-0.35),0.5,0.7,facecolor=c,edgecolor='#333',hatch=hat.get(p),lw=0.5))
    # nome numa linha e base legal por baixo, para os nomes compridos não taparem a base
    ax.text(0.8,y+0.2,k.split('/',1)[1]+f'  ({k.split("/")[0]})',fontsize=7.5,va='center')
    ax.text(0.8,y-0.22,base,fontsize=6.5,va='center',color='#555')
ax.text(0,-len(rows)-1.2,C.NOTA_LEGENDA,fontsize=7,va='center',color='#333')
plt.savefig(sys.argv[1],dpi=150,bbox_inches='tight')
