# 💵 Câmbio Doce — quanto o dólar mexe com o açúcar e o etanol?

O Brasil é o maior exportador de açúcar do mundo e vende em dólar. Este painel mostra, com dados oficiais, quanto do dinheiro que entra em reais vem do **câmbio** e quanto vem do **preço lá fora**, além de comparar etanol e gasolina nos postos de cada estado.

🔗 **Veja funcionando:** https://jmarcelogomesparreira-ship-it.github.io/dolar-acucar-etanol/

![Início](prints/inicio.png)

## O que tem no painel

| Aba | O que mostra |
|---|---|
| **Início** | Dólar de hoje, preço do açúcar exportado em US$ e em R$, etanol ÷ gasolina em MG e um resumo escrito automaticamente |
| **Dólar × Açúcar** | Variação do preço em reais dividida entre efeito do dólar e efeito do preço em dólar, tabela ano a ano, dispersão e correlação móvel |
| **Exportações** | Valor e toneladas por ano (açúcar bruto, refinado e etanol), estados exportadores e embarques por mês |
| **Etanol** | Se o etanol compensa em cada estado (regra dos 70%), preço no posto e ranking dos 27 estados |
| **Simular** | Mexa no dólar e no preço lá fora e veja quanto entra por tonelada |
| **Linha do tempo** | Preço em R$/t com fatos históricos e movimentos que aparecem nos próprios dados |
| **Tabela** | Todos os números mês a mês, com download em CSV |

Também tem tour guiado, botão **?** em cada quadro, central de ajuda com glossário, tema escuro e modo TV.

![Dólar × Açúcar](prints/cambio.png)
![Exportações](prints/export.png)
![Etanol](prints/etanol.png)

<p align="center"><img src="prints/celular.png" width="300" alt="Versão de celular"></p>

## Fontes dos dados

| Fonte | Dado | Frequência |
|---|---|---|
| [Banco Central — PTAX](https://dadosabertos.bcb.gov.br) | Cotação oficial do dólar | diária |
| [Comex Stat (MDIC)](https://comexstat.mdic.gov.br) | Exportação de açúcar e etanol por NCM e por estado (US$ FOB e kg) | mensal |
| [Banco Mundial — Pink Sheet](https://www.worldbank.org/en/research/commodity-markets) | Açúcar no mercado mundial e petróleo Brent | mensal |
| [ANP — Levantamento de Preços](https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos) | Etanol hidratado e gasolina comum nos postos, por estado | mensal |

NCMs usados: açúcar bruto 1701.13 e 1701.14; refinado 1701.91 e 1701.99; etanol 2207.10 e 2207.20.

## Como as contas são feitas

- **US$/t do açúcar exportado** = valor FOB ÷ toneladas (bruto + refinado).
- **R$/t** = US$/t × dólar PTAX médio do mês.
- **Efeito do dólar × efeito do preço**: a variação do R$/t é dividida proporcionalmente ao logaritmo da variação de cada parte.
- **Correlação**: Pearson, com os níveis mensais (dispersão) e com as variações mensais em janelas de 24 meses (correlação móvel).

**Limites:** o preço de exportação é a média de todos os embarques do país, não o preço de uma usina; as usinas fazem hedge, então o câmbio age com atraso; o Comex Stat revisa meses recentes; correlação não é causa.

## Como funciona por trás

```
coletar.py  ──►  dados/dados.js  ──►  index.html
   ▲                                      │
   └── GitHub Actions (toda segunda) ─────┘  publicado no GitHub Pages
```

1. **`coletar.py`** (Python + pandas) baixa as quatro fontes, junta tudo por mês e grava `dados/dados.js`, `dados/dados.json` e `dados/cambio_doce_mensal.csv`.
2. Se uma fonte estiver fora do ar, o coletor mantém os dados anteriores dela e segue com as outras.
3. **`.github/workflows/atualizar.yml`** roda o coletor toda segunda-feira e salva os dados novos no repositório.
4. **`index.html`** é um arquivo único (HTML + CSS + JavaScript, gráficos com Chart.js na pasta `vendor/`). Funciona até abrindo com duplo clique.

Para rodar na sua máquina:

```bash
pip install pandas requests openpyxl
python coletar.py
# depois abra o index.html no navegador
```

## Autor

**Marcelo Parreira** — Iturama/MG · [LinkedIn](https://www.linkedin.com/in/marcelo-jos%C3%A9-gomes-parreira-101b352ab) · [outros projetos](https://jmarcelogomesparreira-ship-it.github.io/)

Projeto 3 de uma série com dados do Banco Central. Os anteriores: [Lupa dos Juros](https://jmarcelogomesparreira-ship-it.github.io/lupa-dos-juros/) e [Raio-X do Crédito Rural](https://jmarcelogomesparreira-ship-it.github.io/raiox-credito-rural/).
