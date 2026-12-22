// PASSO 1 (único passo no browser).
// Com o visualizador do PDM da Câmara aberto (Abrantes ou Palmela): F12 > Console > colar este texto todo > Enter.
// Antes: no visualizador, liga o PDM 2026 e enquadra no ecrã o terreno a analisar (com a margem que quiseres).
// Descarrega SEMPRE todas as camadas do PDM, estejam ligadas ou não no visualizador.
// Pergunta o token e a área (propõe os do último pedido "export" do mapa, ou seja, a vista atual) e descarrega PDM_<Concelho>.json com todas as camadas do PDM,
// incluindo as que têm mais de 2000 polígonos (pedidas por blocos, ex.: perigosidade de incêndio).
(async()=>{
// Um concelho por site. Para um concelho novo: acrescenta uma linha (e o módulo em scripts/municipios/).
const CONCELHOS={
  'sig.cm-abrantes.pt':{nome:'Abrantes',base:'https://sig.cm-abrantes.pt/arcgis/rest/services/PMOTs/PDM_2026/MapServer',servico:'PDM_2026',exemplo:'12237,-28202,16397,-25509'},
  'geoportal.cm-palmela.pt':{nome:'Palmela',base:'https://geoportal.cm-palmela.pt/arcgis/rest/services/PDM2026_vetorial_internet/MapServer',servico:'PDM2026_vetorial_internet',exemplo:'xmin,ymin,xmax,ymax (EPSG:3763)',
    distintos:{6:'resumo',9:'resumo',25:'resumo',30:'resumo',39:'resumo',41:'resumo',46:'resumo'}},
};
const CC=CONCELHOS[location.hostname];
if(!CC){console.log('%cEste script só funciona no visualizador do PDM de: '+Object.values(CONCELHOS).map(c=>c.nome).join(', ')+'. Estás em '+location.hostname+'.','font-size:15px;color:#c00;font-weight:bold');return;}
const BASE=CC.base, SERV=new RegExp(CC.servico+'[^?]*\\/export','i'), SERV0=new RegExp('https?(:|%3A)(\\/|%2F){2}[^?]*'+CC.servico,'i');
console.log('Concelho: '+CC.nome);
// tenta ler o token e a vista atual do último pedido "export" do PDM 2026 que o mapa fez
const lerExport=()=>{
  const u=performance.getEntriesByType('resource').map(r=>r.name)
    .filter(n=>{try{return SERV.test(decodeURIComponent(n))}catch(e){return false}}).pop();
  if(!u) return null;
  const i=u.search(SERV0);        // endereço por trás de um proxy, se houver
  const inner=i>0?u.slice(i):u;
  const p=new URL(/^https?%3A/i.test(inner)?decodeURIComponent(inner):inner).searchParams;
  const sr=(p.get('bboxSR')||'')+''; const b=p.get('bbox');
  return {tok:p.get('token')||'', area:(b&&/3763/.test(sr))?b.split(',').map(v=>Math.round(+v)).join(','):''};
};
let ex=null; try{ex=lerExport();}catch(e){}
if(!ex||!ex.tok){
  // o browser só guarda os primeiros pedidos: limpa a lista e espera por um pedido novo
  try{performance.setResourceTimingBufferSize(5000);performance.clearResourceTimings();}catch(e){}
  console.log('%cCom o cursor do rato, mexe ligeiramente o mapa para que ele volte a carregar o PDM (tens 60 segundos; depois o script continua sozinho).\nDe seguida vão surgir 2 pop-ups para preencheres com o token e o bbox, que estão no separador Network (pedido "export" > Payload).','font-size:15px;color:#c00;font-weight:bold');
  for(let i=0;i<120&&!(ex&&ex.tok);i++){await new Promise(r=>setTimeout(r,500));try{ex=lerExport();}catch(e){}}
}
const tok0=ex?ex.tok:'', area0=ex?ex.area:'';
if(tok0) console.log('Token e área lidos do mapa.');
const tok=(prompt('1/2  Token'+(tok0?' (já encontrado: carrega OK)':'\nNetwork > filtra "export" > clica num pedido > Payload > token > clique direito > Copy value'),tok0)||'').trim();
if(!tok){console.log('Cancelado: falta o token.');return;}
const ar=(prompt('2/2  Área (bbox) em EPSG:3763: xmin,ymin,xmax,ymax'+(area0?'\n(proposta = o que está visível no mapa)':'\nNo mesmo pedido "export" > Payload > bbox > Copy value (confirma bboxSR = 3763)\nExemplo: '+CC.exemplo),area0)||'').split(/[,;\s]+/).filter(Boolean).map(Number);
if(ar.length!==4||ar.some(isNaN)||ar[0]>=ar[2]||ar[1]>=ar[3]){console.log('Área inválida. Exemplo: '+CC.exemplo);return;}
const T='&token='+encodeURIComponent(tok);
const L=await (await fetch(BASE+'/layers?f=json'+T)).json();
if(L.error){console.log('ERRO: '+JSON.stringify(L.error)+'\nSe diz "Invalid Token", copia o token outra vez.');return;}
const out={layers:L.layers.map(l=>({id:l.id,name:l.name,type:l.type,geom:l.geometryType,parent:l.parentLayer,fields:(l.fields||[]).map(f=>f.name),renderer:l.drawingInfo&&l.drawingInfo.renderer})),area:ar,municipio:CC.nome,subcategorias_concelho:{},data:{}};
async function query(id,b){
  const q=BASE+'/'+id+'/query?where=1%3D1&geometry='+b.join(',')+'&geometryType=esriGeometryEnvelope&inSR=3763&outSR=3763&spatialRel=esriSpatialRelIntersects&outFields=*&returnGeometry=true&f=json'+T;
  return await (await fetch(q)).json();
}
async function todas(id,b,d,acc){            // divide em 4 enquanto o servidor cortar nos 2000
  const r=await query(id,b);
  if(r.error) throw new Error(JSON.stringify(r.error));
  if(r.exceededTransferLimit&&d<10){
    const mx=(b[0]+b[2])/2,my=(b[1]+b[3])/2;
    for(const s of [[b[0],b[1],mx,my],[mx,b[1],b[2],my],[b[0],my,mx,b[3]],[mx,my,b[2],b[3]]]) await todas(id,s,d+1,acc);
    return acc;
  }
  const oid=r.objectIdFieldName||((r.fields||[]).find(f=>f.type==='esriFieldTypeOID')||{}).name||'OBJECTID';
  for(const f of r.features||[]) acc.feats[f.attributes[oid]??JSON.stringify(f.geometry).slice(0,200)]=f;
  if(r.exceededTransferLimit) acc.cortada=true;
  return acc;
}
for(const l of L.layers){
  if(l.type!=='Feature Layer') continue;
  try{
    const acc=await todas(l.id,ar,0,{feats:{},cortada:false});
    const fs=Object.values(acc.feats);
    if(fs.length){out.data[l.id]={features:fs,exceededTransferLimit:acc.cortada};}
    console.log(l.id,l.name,fs.length,acc.cortada?'(INCOMPLETA: reduz a área)':'');
  }catch(e){console.log('ERRO na camada',l.id,l.name,e.message);if(/[Tt]oken/.test(e.message)){console.log('Token expirado: copia outro e volta a colar o script.');return;}}
}
// lista das subcategorias do concelho inteiro, para depois dizer quais NÃO existem na área
for(const [id,campo] of Object.entries(CC.distintos||{})){
  try{const r=await (await fetch(BASE+'/'+id+'/query?where=1%3D1&outFields='+campo+'&returnDistinctValues=true&returnGeometry=false&f=json'+T)).json();
      if(!r.error) out.subcategorias_concelho[id]=(r.features||[]).map(f=>f.attributes[campo]).filter(v=>v!=null);}catch(e){}
}
const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify(out)],{type:'application/json'}));a.download='PDM_'+CC.nome+'.json';a.click();
console.log('FEITO: '+Object.keys(out.data).length+' camadas em PDM_'+CC.nome+'.json (pasta Transferências).');
})();
