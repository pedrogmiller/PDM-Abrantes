# Abrantes – PDM 2026

Regulamento: Aviso n.º 23477/2026/2 ([RPDM_Abrantes_Aviso_23477-2026.pdf](RPDM_Abrantes_Aviso_23477-2026.pdf)). Fonte: MuniSIG de Abrantes, serviço `PMOTs/PDM_2026/MapServer`.
Área atual: Herdade da Lampreia (4 prédios + 200 m). Uso avaliado: infraestrutura de produção de energia renovável (eólico, solar).

## Cores

![Legenda](3_Legenda_e_Regras/Legenda_regime.png)

- Sobreiros: condicionado (DIUP, DL 169/2001), mas interdito dentro da Estrutura Ecológica Municipal (RPDM art. 42.º c).
- Espaço Florestal de Proteção (art. 97.º) e o alcance do art. 42.º b) a infraestruturas são leituras estritas, a confirmar com a Câmara/CCDR.
- Matriz com os artigos: [3_Legenda_e_Regras/Matriz_regime_PDM.md](3_Legenda_e_Regras/Matriz_regime_PDM.md). Classificação usada pelos scripts: [`Como_Repetir/scripts/municipios/abrantes.py`](../Como_Repetir/scripts/municipios/abrantes.py).

## Limitações
- RSLEAT (linhas elétricas) e Portaria 419/2012 (REN) foram citados de memória, sem o texto no repositório; estão marcados com ⚠ na matriz.
- A perigosidade de incêndio em `1_Shapefiles/` está generalizada (manchas < 500 m² absorvidas pela vizinha) para se ler bem no mapa. Para medir áreas usa a original exata, `_tecnico/camadas_originais/145_PIF_Abrantes_2025.shp`.
- `_tecnico/agregados/` tem os agregados para o `gerar_implantacao.py`.
