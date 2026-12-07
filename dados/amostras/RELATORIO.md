# Relatório da coleta de teste — 07/12/2026


## 1. Dólar PTAX — Banco Central (Olinda)

- **Linhas:** 2.993
- **Colunas:** cotacaoCompra, cotacaoVenda, dataHoraCotacao, data

Primeiras linhas:
```
   cotacaoCompra  cotacaoVenda          dataHoraCotacao        data
0         2.6923        2.6929  2015-01-02 13:09:00.008  2015-01-02
1         2.7101        2.7107  2015-01-05 13:05:39.045  2015-01-05
2         2.7016        2.7023  2015-01-06 13:02:40.508  2015-01-06
3         2.6801        2.6807  2015-01-07 13:03:26.355  2015-01-07
4         2.6913        2.6919  2015-01-08 13:14:50.913  2015-01-08
```
Últimas linhas:
```
      cotacaoCompra  cotacaoVenda            dataHoraCotacao        data
2988         5.5680        5.5686  2026-12-01 13:08:23.32688  2026-12-01
2989         5.5906        5.5912  2026-12-02 13:03:17.77758  2026-12-02
2990         5.6059        5.6065  2026-12-03 13:07:19.57246  2026-12-03
2991         5.6928        5.6934  2026-12-04 13:09:23.81406  2026-12-04
2992         5.6700        5.6706  2026-12-07 13:08:17.76025  2026-12-07
```

**Status:** ✅ ok

## 2. SGS — Banco Central (dólar série 1 e Selic série 432, últimos 10)


**Série 1**
- **Linhas:** 10
- **Colunas:** data, valor

Primeiras linhas:
```
         data   valor
0  24/11/2026  5.8573
1  25/11/2026  5.8825
2  26/11/2026  5.7446
```
Últimas linhas:
```
         data   valor
7  03/12/2026  5.6065
8  04/12/2026  5.6934
9  07/12/2026  5.6706
```


**Série 432**
- **Linhas:** 10
- **Colunas:** data, valor

Primeiras linhas:
```
         data  valor
0  30/11/2026  13.75
1  01/12/2026  13.75
2  02/12/2026  13.75
```
Últimas linhas:
```
         data  valor
7  07/12/2026  13.75
8  08/12/2026  13.75
9  09/12/2026  13.75
```

**Status:** ✅ ok

## 3. Exportações — Comex Stat (MDIC)

Última atualização: `{"updated": "2026-12-04", "year": "2026", "monthNumber": "11"}`

**NCMs candidatos (tabela oficial):**

- `17011300` ✅ {"id": "17011300", "text": "Açúcar de cana mencionado na nota 2 da posição 1701"}
- `17011400` ✅ {"id": "17011400", "text": "Outros açúcares de cana"}
- `17019100` ✅ {"id": "17019100", "text": "Outros açúcares de cana, beterraba, com aromatizante corante"}
- `17019900` ✅ {"id": "17019900", "text": "Outros açúcares de cana, beterraba, sacarose químicamente pura, sol."}
- `22071000` ✅ {"id": "22071000", "text": "Álcool etílico não desnaturado, com volume de teor alcoólico >= 80%"}
- `22071010` ✅ {"id": "22071010", "text": "Álcool etílico não desnaturado, com um teor alcoólico, em volume, igual ou superior a 80 % vol, com um teor de água igual ou inferior a 1 % vol"}
- `22071090` ✅ {"id": "22071090", "text": "Outro álcool etílico não desnaturado"}
- `22072000` ❌ não existe (HTTP 200)
- `22072010` ✅ {"id": "22072010", "text": "Álcool etílico desnaturado com qualquer teor alcoólico"}
- `22072011` ✅ {"id": "22072011", "text": "Álcool etílico com um teor de água igual ou inferior a 1 % vol"}
- `22072019` ✅ {"id": "22072019", "text": "Outro álcool etílico desnaturado"}

Resposta crua (início), ano 2015, HTTP 200:
```
{"data":{"list":[{"coNcm":"17011400","year":"2015","monthNumber":"12","ncm":"Outros a\u00e7\u00facares de cana","metricFOB":"636074598","metricKG":"2184501503"},{"coNcm":"17011400","year":"2015","monthNumber":"03","ncm":"Outros a\u00e7\u00facares de cana","metricFOB":"618494160","metricKG":"1816935735"},{"coNcm":"17011400","year":"2015","monthNumber":"01","ncm":"Outros a\u00e7\u00facares de cana","metricFOB":"614548272","metricKG":"1747856928"},{"coNcm":"17011400","year":"2015","monthNumber":"07","ncm":"Outros a\u00e7\u00facares de cana","metricFOB":"596840200","metricKG":"1952307021"},{"coNcm":"17011400","year":"2015","monthNumber":"10","ncm":"Outros a\u00e7\u00facares de cana","metricFOB":"592455893","metricKG":"2071237497"},{"coNcm":"17011400","year":"2015","monthNumber":"11","ncm":"Outros a\u00e7\u00facares de cana","metricFOB":"580266804","metricKG":"2001854642"},{"coNcm":"17011400","year":"2015","monthNumber":"06","ncm":"Outros a\u00e7\u00facares de cana","metricFOB":"476731346","metricKG":"1497884740"},{"coNcm":"17011400","year":"2015","monthNumber":"05","ncm":"Outros a\u00e7\u00facares de cana","metricFOB":"437660152","metricKG":"1331075199"},{"coNcm":"17011400","year":"201
```

**Exportação mensal por NCM:**
- **Linhas:** 1.043
- **Colunas:** coNcm, year, monthNumber, ncm, metricFOB, metricKG

Primeiras linhas:
```
      coNcm  year monthNumber                      ncm  metricFOB    metricKG
0  17011400  2015          12  Outros açúcares de cana  636074598  2184501503
1  17011400  2015          03  Outros açúcares de cana  618494160  1816935735
2  17011400  2015          01  Outros açúcares de cana  614548272  1747856928
3  17011400  2015          07  Outros açúcares de cana  596840200  1952307021
4  17011400  2015          10  Outros açúcares de cana  592455893  2071237497
```
Últimas linhas:
```
         coNcm  year monthNumber                                                             ncm metricFOB metricKG
1038  22072019  2026          02                                Outro álcool etílico desnaturado       503      179
1039  22072011  2026          06  Álcool etílico com um teor de água igual ou inferior a 1 % vol       449      200
1040  17011300  2026          04             Açúcar de cana mencionado na nota 2 da posição 1701       294      138
1041  22072019  2026          01                                Outro álcool etílico desnaturado        85       14
1042  22072011  2026          04  Álcool etílico com um teor de água igual ou inferior a 1 % vol        55        7
```


**Amostra 2025 por estado:**
- **Linhas:** 102
- **Colunas:** coNcm, year, ncm, state, metricFOB, metricKG

Primeiras linhas:
```
      coNcm  year                                                                   ncm               state   metricFOB     metricKG
0  17011400  2025                                               Outros açúcares de cana           São Paulo  7061040290  17549540298
1  17011400  2025                                               Outros açúcares de cana        Minas Gerais  1774087817   4228805438
2  17019900  2025  Outros açúcares de cana, beterraba, sacarose químicamente pura, sol.           São Paulo  1299494499   2852484041
3  17011400  2025                                               Outros açúcares de cana              Paraná  1148145321   2740815633
4  17011400  2025                                               Outros açúcares de cana  Mato Grosso do Sul   782807445   1893656906
5  17011400  2025                                               Outros açúcares de cana               Goiás   544906690   1300623872
6  17011400  2025                                               Outros açúcares de cana             Alagoas   508552154   1181111946
7  22071090  2025                                  Outro álcool etílico não desnaturado           São Paulo   414919989    595788302
```
Últimas linhas:
```
        coNcm  year                                                                                                                                              ncm           state metricFOB metricKG
94   22071010  2025  Álcool etílico não desnaturado, com um teor alcoólico, em volume, igual ou superior a 80 % vol, com um teor de água igual ou inferior a 1 % vol      Pernambuco        28        4
95   22072019  2025                                                                                                                 Outro álcool etílico desnaturado  Santa Catarina        27        6
96   17011300  2025                                                                                              Açúcar de cana mencionado na nota 2 da posição 1701          Paraná        17       10
97   22071090  2025                                                                                                             Outro álcool etílico não desnaturado           Bahia        17        6
98   17011300  2025                                                                                              Açúcar de cana mencionado na nota 2 da posição 1701        Maranhão        17        0
99   22072019  2025                                                                                                                 Outro álcool etílico desnaturado           Bahia        14        7
100  17011300  2025                                                                                              Açúcar de cana mencionado na nota 2 da posição 1701           Amapá        10       30
101  22071090  2025                                                                                                             Outro álcool etílico não desnaturado           Amapá         7        2
```

**Status:** ✅ ok

## 4. Açúcar internacional — Banco Mundial (Pink Sheet mensal)

Links achados na página: ['https://thedocs.worldbank.org/en/doc/74e8be41ceb20fa0da750cda2f6b9e4e-0050012026/related/CMO-Historical-Data-Monthly.xlsx']
Arquivo baixado de: https://thedocs.worldbank.org/en/doc/74e8be41ceb20fa0da750cda2f6b9e4e-0050012026/related/CMO-Historical-Data-Monthly.xlsx (0.6 MB)
- **Linhas:** 203
- **Colunas:** mes, Crude oil, Brent [($/bbl)], Sugar, EU [($/kg)], Sugar, US [($/kg)], Sugar, world [($/kg)]

Primeiras linhas:
```
         mes Crude oil, Brent [($/bbl)] Sugar, EU [($/kg)] Sugar, US [($/kg)] Sugar, world [($/kg)]
606  2010M01                       76.4               0.48               0.87                  0.58
607  2010M02                       74.3               0.46               0.89                  0.56
608  2010M03                       79.3               0.45               0.77                  0.41
609  2010M04                         85               0.45               0.68                  0.36
```
Últimas linhas:
```
         mes Crude oil, Brent [($/bbl)] Sugar, EU [($/kg)] Sugar, US [($/kg)] Sugar, world [($/kg)]
805  2026M08                       90.9               0.38               0.82                  0.38
806  2026M09                      116.8               0.38               0.85                  0.41
807  2026M10                        125               0.37               0.92                  0.43
808  2026M11                       95.3               0.36                0.9                  0.39
```

**Status:** ✅ ok

## 5. Etanol e gasolina no posto — ANP (série mensal por estado)

- página não abriu: https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/precos-revenda-e-de-distribuicao-combustiveis/serie-historica-do-levantamento-de-precos (https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/precos-revenda-e-de-distribuicao-combustiveis/serie-historica-do-levantamento-de-precos -> HTTP 404)
Planilhas .xlsx achadas nas páginas da ANP:
- https://www.gov.br/anp/pt-br/acesso-a-informacao/institucional/agenda-dirigentes/agendadirigentesate2020.xlsx
- https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/arquivos-lpc/2026/resumo_semanal_lpc_2026_11_29-2026_12_05.xlsx
- https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/arquivos-lpc/2026/revendas_lpc_2026_11_29-2026_12_05.xlsx
- https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/arquivos-lpc/2026/resumo_semanal_lpc_2026_11_22-2026_11_28.xlsx
- https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/arquivos-lpc/2026/revendas_lpc_2026_11_22-2026_11_28.xlsx
- https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/arquivos-lpc/2026/resumo_semanal_lpc_2026_11_15_2026-11-21.xlsx
- https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/arquivos-lpc/2026/revendas_lpc_2026_11_15-2026_11_21.xlsx
- https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/arquivos-lpc/2026/resumo_semanal_lpc_2026_11_08-2026_11_14.xlsx
- https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/arquivos-lpc/2026/revendas_lpc_2026_11_08-2026_11_14.xlsx
- https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/arquivos-lpc/2026/resumo_semanal_lpc_2026_11_01-2026_11_07.xlsx
- https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/arquivos-lpc/2026/revendas_lpc_2026_11_01-2026_11_07.xlsx
- https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/arquivos-lpc/2026/resumo_semanal_lpc_2026_10_25-2026_10_31.xlsx
- https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/arquivos-lpc/2026/revendas_lpc_2026_10_25-2026_10_31.xlsx
- https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/arquivos-lpc/2026/resumo_semanal_lpc_2026_10_18-2026_10_24.xlsx
- https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/arquivos-lpc/2026/revendas_lpc_2026_10_18-2026_10_24.xlsx
- https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/arquivos-lpc/2026/resumo_semanal_lpc_2026_10_11-2026_10_17.xlsx
- https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/arquivos-lpc/2026/revendas_lpc_2026_10_11-2026_10_17.xlsx
- https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/arquivos-lpc/2026/resumo_semanal_lpc_2026-10-04_2026-10-10.xlsx
- https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/arquivos-lpc/2026/revendas_lpc_2026-10-04_2026-10-10.xlsx
- https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/arquivos-lpc/2026/resumo_semanal_lpc_2026-09-27_2026-10-03.xlsx

**Arquivo:** https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/precos-revenda-e-de-distribuicao-combustiveis/shlp/mensal/mensal-estados-desde-jan2013.xlsx (2.9 MB)
Produtos no arquivo: ['ETANOL HIDRATADO', 'GASOLINA ADITIVADA', 'GASOLINA COMUM', 'GLP', 'GNV', 'OLEO DIESEL', 'OLEO DIESEL S10']
- **Linhas:** 8.947
- **Colunas:** MÊS, PRODUTO, REGIÃO, ESTADO, NÚMERO DE POSTOS PESQUISADOS, UNIDADE DE MEDIDA, PREÇO MÉDIO REVENDA, DESVIO PADRÃO REVENDA, PREÇO MÍNIMO REVENDA, PREÇO MÁXIMO REVENDA, MARGEM MÉDIA REVENDA, COEF DE VARIAÇÃO REVENDA, PREÇO MÉDIO DISTRIBUIÇÃO, DESVIO PADRÃO DISTRIBUIÇÃO, PREÇO MÍNIMO DISTRIBUIÇÃO, PREÇO MÁXIMO DISTRIBUIÇÃO, COEF DE VARIAÇÃO DISTRIBUIÇÃO

Primeiras linhas:
```
16                  MÊS           PRODUTO    REGIÃO    ESTADO NÚMERO DE POSTOS PESQUISADOS UNIDADE DE MEDIDA PREÇO MÉDIO REVENDA DESVIO PADRÃO REVENDA PREÇO MÍNIMO REVENDA PREÇO MÁXIMO REVENDA MARGEM MÉDIA REVENDA COEF DE VARIAÇÃO REVENDA PREÇO MÉDIO DISTRIBUIÇÃO DESVIO PADRÃO DISTRIBUIÇÃO PREÇO MÍNIMO DISTRIBUIÇÃO PREÇO MÁXIMO DISTRIBUIÇÃO COEF DE VARIAÇÃO DISTRIBUIÇÃO
17  2013-01-01 00:00:00  ETANOL HIDRATADO     NORTE      ACRE                          166              R$/l               2.552                 0.132                 2.35                 3.12                0.367                    0.052                    2.185                      0.126                    1.6239                    2.4745                         0.058
18  2013-01-01 00:00:00  ETANOL HIDRATADO  NORDESTE   ALAGOAS                          460              R$/l               2.303                 0.071                 2.15                  2.6                0.256                    0.031                    2.047                      0.081                    1.7071                    2.2281                          0.04
19  2013-01-01 00:00:00  ETANOL HIDRATADO     NORTE     AMAPA                           38              R$/l               2.258                 0.048                 2.15                 2.32                0.285                    0.021                    1.973                          0                     1.973                     1.973                             0
20  2013-01-01 00:00:00  ETANOL HIDRATADO     NORTE  AMAZONAS                          376              R$/l               2.319                 0.087                 2.22                 2.95                0.198                    0.038                    2.121                      0.046                    1.9941                    2.2269                         0.022
```
Últimas linhas:
```
16                     MÊS         PRODUTO    REGIÃO          ESTADO NÚMERO DE POSTOS PESQUISADOS UNIDADE DE MEDIDA PREÇO MÉDIO REVENDA DESVIO PADRÃO REVENDA PREÇO MÍNIMO REVENDA PREÇO MÁXIMO REVENDA MARGEM MÉDIA REVENDA COEF DE VARIAÇÃO REVENDA PREÇO MÉDIO DISTRIBUIÇÃO DESVIO PADRÃO DISTRIBUIÇÃO PREÇO MÍNIMO DISTRIBUIÇÃO PREÇO MÁXIMO DISTRIBUIÇÃO COEF DE VARIAÇÃO DISTRIBUIÇÃO
27216  2026-11-01 00:00:00  GASOLINA COMUM       SUL  SANTA CATARINA                          780              R$/l                 6.3                 0.276                 5.69                 7.09                    -                    0.044                        -                          -                         -                         -                             -
27217  2026-11-01 00:00:00  GASOLINA COMUM   SUDESTE       SAO PAULO                         5633              R$/l                6.36                 0.386                 5.39                 8.97                    -                    0.061                        -                          -                         -                         -                             -
27218  2026-11-01 00:00:00  GASOLINA COMUM  NORDESTE         SERGIPE                          162              R$/l                 6.9                 0.076                  6.7                 6.99                    -                    0.011                        -                          -                         -                         -                             -
27219  2026-11-01 00:00:00  GASOLINA COMUM     NORTE       TOCANTINS                          189              R$/l                6.86                 0.291                 5.91                 7.29                    -                    0.042                        -                          -                         -                         -                             -
```


**Arquivo:** https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/precos-revenda-e-de-distribuicao-combustiveis/shlp/mensal/mensal-brasil-desde-jan2013.xlsx (0.1 MB)
Produtos no arquivo: ['ETANOL HIDRATADO', 'GASOLINA ADITIVADA', 'GASOLINA COMUM', 'GLP', 'GNV', 'OLEO DIESEL', 'OLEO DIESEL S10']
- **Linhas:** 332
- **Colunas:** MÊS, PRODUTO, NÚMERO DE POSTOS PESQUISADOS, UNIDADE DE MEDIDA, PREÇO MÉDIO REVENDA, DESVIO PADRÃO REVENDA, PREÇO MÍNIMO REVENDA, PREÇO MÁXIMO REVENDA, MARGEM MÉDIA REVENDA, COEF DE VARIAÇÃO REVENDA, PREÇO MÉDIO DISTRIBUIÇÃO, DESVIO PADRÃO DISTRIBUIÇÃO, PREÇO MÍNIMO DISTRIBUIÇÃO, PREÇO MÁXIMO DISTRIBUIÇÃO, COEF DE VARIAÇÃO DISTRIBUIÇÃO

Primeiras linhas:
```
16                  MÊS           PRODUTO NÚMERO DE POSTOS PESQUISADOS UNIDADE DE MEDIDA PREÇO MÉDIO REVENDA DESVIO PADRÃO REVENDA PREÇO MÍNIMO REVENDA PREÇO MÁXIMO REVENDA MARGEM MÉDIA REVENDA COEF DE VARIAÇÃO REVENDA PREÇO MÉDIO DISTRIBUIÇÃO DESVIO PADRÃO DISTRIBUIÇÃO PREÇO MÍNIMO DISTRIBUIÇÃO PREÇO MÁXIMO DISTRIBUIÇÃO COEF DE VARIAÇÃO DISTRIBUIÇÃO
17  2013-01-01 00:00:00  ETANOL HIDRATADO                        39584              R$/l               1.956                 0.244                1.479                 3.12                0.266                    0.125                     1.69                      0.222                    1.2199                    2.4745                         0.131
18  2013-01-01 00:00:00    GASOLINA COMUM                        41990              R$/l               2.763                 0.148                2.229                3.899                0.386                    0.054                    2.377                      0.109                    2.0803                    2.8949                         0.046
23  2013-02-01 00:00:00  ETANOL HIDRATADO                        32570              R$/l                   2                 0.239                 1.48                 3.15                0.267                     0.12                    1.733                      0.217                    1.2999                    2.6006                         0.125
24  2013-02-01 00:00:00    GASOLINA COMUM                        34664              R$/l               2.887                 0.146                 2.39                3.899                0.424                    0.051                    2.463                      0.106                     2.095                    2.9653                         0.043
```
Últimas linhas:
```
16                    MÊS           PRODUTO NÚMERO DE POSTOS PESQUISADOS UNIDADE DE MEDIDA PREÇO MÉDIO REVENDA DESVIO PADRÃO REVENDA PREÇO MÍNIMO REVENDA PREÇO MÁXIMO REVENDA MARGEM MÉDIA REVENDA COEF DE VARIAÇÃO REVENDA PREÇO MÉDIO DISTRIBUIÇÃO DESVIO PADRÃO DISTRIBUIÇÃO PREÇO MÍNIMO DISTRIBUIÇÃO PREÇO MÁXIMO DISTRIBUIÇÃO COEF DE VARIAÇÃO DISTRIBUIÇÃO
1073  2026-10-01 00:00:00  ETANOL HIDRATADO                        15950              R$/l                4.12                 0.549                 3.09                 7.09                    -                    0.133                        -                          -                         -                         -                             -
1075  2026-10-01 00:00:00    GASOLINA COMUM                        18719              R$/l                6.51                 0.408                 5.36                 9.92                    -                    0.063                        -                          -                         -                         -                             -
1080  2026-11-01 00:00:00  ETANOL HIDRATADO                        17170              R$/l                4.26                 0.471                 3.19                  6.6                    -                     0.11                        -                          -                         -                         -                             -
1082  2026-11-01 00:00:00    GASOLINA COMUM                        20124              R$/l                6.47                 0.405                 5.19                 8.99                    -                    0.063                        -                          -                         -                         -                             -
```

Resumo semanal não baixou: https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/arquivos-lpc/2026/resumo_semanal_lpc_2026_11_29-2026_12_05.xlsx -> HTTP 404
**Status:** ✅ ok

## 6. CEPEA/ESALQ

Não coletado: o site proíbe robôs (robots.txt). Fica como planilha manual opcional.