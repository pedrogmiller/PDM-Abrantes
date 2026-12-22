# Palmela – PDM revisto (2026)

Regulamento: Aviso n.º 19743/2026/2, DR 2.ª série n.º 153, 10/08/2026, em vigor desde 11/08/2026 ([RPDM_Palmela_Aviso_19743-2026.pdf](RPDM_Palmela_Aviso_19743-2026.pdf)). Substitui o PDM de 1997.
Fonte dos polígonos: serviço `PDM2026_vetorial_internet` do MuniSIG de Palmela, por trás do visualizador [Ordenamento](https://geoportal.cm-palmela.pt/MuniSIG/Html5Viewer/index.html?viewer=INTER_Ordenamento.Ordenamento). Uso avaliado: centro electroprodutor renovável (solar, eólico).

## Como se organizam as camadas em Palmela
Cada camada do serviço junta várias subcategorias; o nome de cada uma está no campo `resumo` (o mesmo texto da legenda do visualizador). O script faz um shapefile por valor do `resumo`, com o número da planta à frente:

| Prefixo | Planta |
|---|---|
| P1.1 | Ordenamento – Classificação e Qualificação do Solo |
| P1.2 – EEM | Ordenamento – Estrutura Ecológica Municipal |
| P1.3 | Ordenamento – Riscos |
| P1.4, P1.5, P1.6 | Ordenamento – Valores Patrimoniais, Classificação Acústica |
| P2.1.1 – REN | Condicionantes – Reserva Ecológica Nacional |
| P2.1.2 | Condicionantes – Recursos Naturais (domínio hídrico, RAN, sobreiros, DFCI, Rede Natura, áreas protegidas) |
| P2.1.3 | Condicionantes – Património, Equipamentos, Infraestruturas, Atividades Perigosas |
| P6 | Planta complementar – Rede Viária (informativa) |

## Artigos-chave do RPDM para renováveis
- **Art. 83.º/9:** admite renováveis (nomeadamente fotovoltaico) só em **Espaços Agrícolas de Produção (AP)** e **Espaços Florestais de Produção (FP)**, exceto em povoamentos de sobreiro, após ponderação da Câmara dos efeitos na paisagem. Nas outras subcategorias de solo rústico não estão previstas (leitura a contrario, a confirmar com a CM).
- **Art. 7.º/3:** na Rede Natura 2000, fora do solo urbano, as renováveis são **interditas** (exceto autoconsumo).
- **Art. 43.º/4:** na EEM, às áreas de REN e RAN aplica-se a legislação própria; ao contrário de Abrantes, a EEM de Palmela não junta interdições próprias.
- **Art. 17.º:** perigosidade de incêndio alta e muito alta remete para o DL 82/2021 (energia excecionada no art. 60.º/2 c).
- **Art. 13.º/2:** suscetibilidade sísmica com geologia desfavorável: a CM pode pedir estudos geotécnicos.
- **Art. 90.º/2:** novas explorações de recursos energéticos e geológicos em AP e FP, fora de sobreiros e de corredores ecológicos do PROFLVT, com estudo de viabilidade.

A tabela de regime completa está em [`Como_Repetir/scripts/municipios/palmela.py`](../Como_Repetir/scripts/municipios/palmela.py). Os Espaços Naturais e Paisagísticos (PNA, RNES, Marateca e Zambujal, Galerias Ripícolas) ainda não estão classificados: o passo 5 avisa `em falta` se um terreno os tocar.

## Limitações
- RJREN: DL 166/2008 na versão consolidada de 29/06/2026 (Anexo II republicado pelo DL 124/2019; art. 21.º alterado pelo DL 129/2026). Confirmar com a CCDR LVT o procedimento.
- O regime da tabela é para **centrais renováveis**. Para um **BESS autónomo** não serve: o armazenamento não está no Anexo II do RJREN (em REN só por relevante interesse público, art. 21.º) e o RPDM não o prevê de forma expressa em AP/FP (só como infraestrutura, art. 100.º/4, ou apoio a uma central, art. 83.º/9).
- Servidão das estradas municipais (Lei 2110/61) citada de memória (⚠).
