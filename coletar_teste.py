"""
Coletor de TESTE do projeto Dólar × Açúcar/Etanol.
Baixa uma amostra de cada fonte e grava em dados/amostras/,
com um RELATORIO.md dizendo o que veio (colunas, linhas, primeiras e últimas linhas).
Cada fonte roda separada: se uma falhar, as outras continuam.
"""
import io, json, re, sys, time, traceback
from datetime import date
from pathlib import Path

import pandas as pd
import requests

SAIDA = Path("dados/amostras")
SAIDA.mkdir(parents=True, exist_ok=True)
BRUTOS = Path("dados/brutos")
BRUTOS.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                    "(KHTML, like Gecko) Chrome/124.0 Safari/537.36"}
HOJE = date.today()
relatorio = [f"# Relatório da coleta de teste — {HOJE:%d/%m/%Y}\n"]


def log(txt=""):
    print(txt)
    relatorio.append(txt)


def get(url, tentativas=3, **kw):
    kw.setdefault("timeout", 120)
    kw.setdefault("headers", UA)
    ult = None
    for i in range(tentativas):
        try:
            r = requests.get(url, **kw)
            if r.status_code == 200:
                return r
            ult = f"HTTP {r.status_code}"
        except Exception as e:  # noqa
            ult = repr(e)
        time.sleep(3 * (i + 1))
    raise RuntimeError(f"{url} -> {ult}")


def resumo(df, nome, n=5):
    log(f"- **Linhas:** {len(df):,}".replace(",", "."))
    log(f"- **Colunas:** {', '.join(map(str, df.columns))}")
    log("\nPrimeiras linhas:\n```\n" + df.head(n).to_string() + "\n```")
    log("Últimas linhas:\n```\n" + df.tail(n).to_string() + "\n```\n")
    df.to_csv(SAIDA / f"{nome}.csv", index=False)


def fonte(titulo):
    def deco(fn):
        def run():
            log(f"\n## {titulo}\n")
            try:
                fn()
                log("**Status:** ✅ ok")
            except Exception as e:  # noqa
                log(f"**Status:** ❌ falhou — `{e}`")
                log("```\n" + traceback.format_exc()[-1500:] + "\n```")
        return run
    return deco


# ---------------------------------------------------------------- 1. PTAX
@fonte("1. Dólar PTAX — Banco Central (Olinda)")
def ptax():
    url = ("https://olinda.bcb.gov.br/olinda/servico/PTAX/versao/v1/odata/"
           "CotacaoDolarPeriodo(dataInicial=@i,dataFinalCotacao=@f)"
           f"?@i='01-01-2015'&@f='{HOJE:%m-%d-%Y}'&$format=json"
           "&$select=cotacaoCompra,cotacaoVenda,dataHoraCotacao")
    d = pd.DataFrame(get(url).json()["value"])
    d["data"] = pd.to_datetime(d["dataHoraCotacao"]).dt.date
    resumo(d, "ptax_diario")


# ---------------------------------------------------------------- 2. SGS
@fonte("2. SGS — Banco Central (dólar série 1 e Selic série 432, últimos 10)")
def sgs():
    for cod in (1, 432):
        url = f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{cod}/dados/ultimos/10?formato=json"
        d = pd.DataFrame(get(url).json())
        log(f"\n**Série {cod}**")
        resumo(d, f"sgs_{cod}", n=3)


# ---------------------------------------------------------------- 3. Comex Stat
COMEX = "https://api-comexstat.mdic.gov.br"
NCMS = ["17011300", "17011400", "17019100", "17019900",
        "22071000", "22071010", "22071090", "22072000", "22072010", "22072011", "22072019"]


@fonte("3. Exportações — Comex Stat (MDIC)")
def comex():
    upd = get(f"{COMEX}/general/dates/updated").json()
    log(f"Última atualização: `{json.dumps(upd.get('data'), ensure_ascii=False)}`\n")
    ultimo = f"{upd['data']['year']}-{int(upd['data']['monthNumber']):02d}"

    # 3a) quais NCMs existem e o nome de cada um
    log("**NCMs candidatos (tabela oficial):**\n")
    validos = []
    for n in NCMS:
        try:
            r = requests.get(f"{COMEX}/tables/ncm/{int(n)}", headers=UA, timeout=60)
            j = r.json() if r.status_code == 200 else {}
            dado = j.get("data")
            if isinstance(dado, list):
                dado = dado[0] if dado else None
            if dado:
                validos.append(n)
                log(f"- `{n}` ✅ {json.dumps(dado, ensure_ascii=False)[:300]}")
            else:
                log(f"- `{n}` ❌ não existe (HTTP {r.status_code})")
        except Exception as e:  # noqa
            log(f"- `{n}` ❓ erro {e!r}")
    if not validos:
        validos = NCMS

    # 3b) exportação mensal por NCM desde 2015, um ano por vez
    linhas = []
    for ano in range(2015, int(ultimo[:4]) + 1):
        fim = ultimo if ano == int(ultimo[:4]) else f"{ano}-12"
        corpo = {"flow": "export", "monthDetail": True,
                 "period": {"from": f"{ano}-01", "to": fim},
                 "filters": [{"filter": "ncm", "values": validos}],
                 "details": ["ncm"], "metrics": ["metricFOB", "metricKG"]}
        for t in range(3):
            r = requests.post(f"{COMEX}/general?language=pt", json=corpo, headers=UA, timeout=180)
            if r.status_code == 200:
                break
            time.sleep(5 * (t + 1))
        if ano == 2015:
            log(f"\nResposta crua (início), ano 2015, HTTP {r.status_code}:\n```\n{r.text[:1200]}\n```")
        if r.status_code != 200:
            log(f"- {ano}: HTTP {r.status_code} {r.text[:200]}")
            continue
        j = r.json()
        lista = (j.get("data") or {}).get("list", []) if isinstance(j.get("data"), dict) else j.get("data", [])
        linhas += lista
        time.sleep(2)
    d = pd.json_normalize(linhas)
    log("\n**Exportação mensal por NCM:**")
    resumo(d, "comex_export_ncm_mensal")

    # 3c) amostra por estado (2025) para ver se MG aparece
    corpo = {"flow": "export", "monthDetail": False,
             "period": {"from": "2025-01", "to": "2025-12"},
             "filters": [{"filter": "ncm", "values": validos}],
             "details": ["ncm", "state"], "metrics": ["metricFOB", "metricKG"]}
    r = requests.post(f"{COMEX}/general?language=pt", json=corpo, headers=UA, timeout=180)
    if r.status_code == 200:
        j = r.json()
        lista = (j.get("data") or {}).get("list", []) if isinstance(j.get("data"), dict) else j.get("data", [])
        log("\n**Amostra 2025 por estado:**")
        resumo(pd.json_normalize(lista), "comex_export_ncm_uf_2025", n=8)
    else:
        log(f"\nAmostra por estado: HTTP {r.status_code} {r.text[:300]}")


# ---------------------------------------------------------------- 4. Banco Mundial
WB_PAGINA = "https://www.worldbank.org/en/research/commodity-markets"
WB_CANDIDATOS = [
    "https://thedocs.worldbank.org/en/doc/74e8be41ceb20fa0da750cda2f6b9e4e-0050012026/related/CMO-Historical-Data-Monthly.xlsx",
    "https://thedocs.worldbank.org/en/doc/18675f1d1639c7a34d463f59263ba0a2-0050012025/related/CMO-Historical-Data-Monthly.xlsx",
    "https://thedocs.worldbank.org/en/doc/5d903e848db1d1b83e0ec8f744e55570-0350012021/related/CMO-Historical-Data-Monthly.xlsx",
]


@fonte("4. Açúcar internacional — Banco Mundial (Pink Sheet mensal)")
def banco_mundial():
    urls = []
    try:
        html = get(WB_PAGINA).text
        urls += re.findall(r'https?://[^"\']+CMO-Historical-Data-Monthly\.xlsx', html)
        log(f"Links achados na página: {urls[:3]}")
    except Exception as e:  # noqa
        log(f"Página do Banco Mundial não abriu: {e}")
    urls += WB_CANDIDATOS
    conteudo = None
    for u in dict.fromkeys(urls):
        try:
            conteudo = get(u, tentativas=2).content
            log(f"Arquivo baixado de: {u} ({len(conteudo)/1e6:.1f} MB)")
            break
        except Exception as e:  # noqa
            log(f"- falhou: {u} ({e})")
    if conteudo is None:
        raise RuntimeError("nenhum link do Pink Sheet funcionou")
    (BRUTOS / "bancomundial_CMO-Historical-Data-Monthly.xlsx").write_bytes(conteudo)
    bruto = pd.read_excel(io.BytesIO(conteudo), sheet_name="Monthly Prices", header=None)
    lin = next(i for i in range(15) if bruto.iloc[i].astype(str).str.contains("Sugar", case=False).any())
    cab = bruto.iloc[lin].fillna("").astype(str).str.strip()
    unid = bruto.iloc[lin + 1].fillna("").astype(str).str.strip()
    cols = [0] + [i for i, c in enumerate(cab) if re.search(r"sugar|crude oil, brent", c, re.I)]
    d = bruto.iloc[lin + 2:, cols].copy()
    d.columns = ["mes"] + [f"{cab[i]} [{unid[i]}]" for i in cols[1:]]
    d = d[d["mes"].astype(str).str.match(r"^\d{4}M\d{2}$")]
    d = d[d["mes"] >= "2010M01"]
    resumo(d, "bancomundial_acucar_mensal", n=4)


# ---------------------------------------------------------------- 5. ANP
ANP_PAGINAS = [
    "https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/levantamento-de-precos-de-combustiveis-ultimas-semanas-pesquisadas",
    "https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/precos-revenda-e-de-distribuicao-combustiveis/serie-historica-do-levantamento-de-precos",
]
ANP_CANDIDATOS = [
    "https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/precos-revenda-e-de-distribuicao-combustiveis/shlp/mensal/mensal-estados-desde-jan2013.xlsx",
    "https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/precos-revenda-e-de-distribuicao-combustiveis/shlp/mensal/mensal-brasil-desde-jan2013.xlsx",
]


@fonte("5. Etanol e gasolina no posto — ANP (série mensal por estado)")
def anp():
    achados = []
    for p in ANP_PAGINAS:
        try:
            html = get(p, tentativas=2).text
            achados += re.findall(r'https?://[^"\']+\.xlsx', html)
        except Exception as e:  # noqa
            log(f"- página não abriu: {p} ({e})")
    mensais = [u for u in dict.fromkeys(achados) if "mensal" in u.lower()]
    log("Planilhas .xlsx achadas nas páginas da ANP:")
    for u in list(dict.fromkeys(achados))[:20]:
        log(f"- {u}")
    baixou = 0
    for u in dict.fromkeys(mensais + ANP_CANDIDATOS):
        try:
            conteudo = get(u, tentativas=2).content
        except Exception as e:  # noqa
            log(f"- falhou: {u} ({e})")
            continue
        baixou += 1
        nome = u.rsplit("/", 1)[-1].replace(".xlsx", "")
        (BRUTOS / f"anp_{nome}.xlsx").write_bytes(conteudo)
        log(f"\n**Arquivo:** {u} ({len(conteudo)/1e6:.1f} MB)")
        bruto = pd.read_excel(io.BytesIO(conteudo), header=None)
        lin = next(i for i in range(40)
                   if (bruto.iloc[i].fillna("").astype(str).str.strip().str.upper() == "PRODUTO").any())
        d = bruto.iloc[lin + 1:].copy()
        d.columns = bruto.iloc[lin].astype(str).str.strip()
        col = next(c for c in d.columns if "PRODUTO" in c.upper())
        log(f"Produtos no arquivo: {sorted(d[col].dropna().astype(str).unique())}")
        d = d[d[col].astype(str).str.upper().str.contains("ETANOL|GASOLINA COMUM")]
        resumo(d, f"anp_{nome}", n=4)
    semanais = [u for u in dict.fromkeys(achados) if "resumo_semanal" in u]
    if semanais:
        try:
            (BRUTOS / "anp_resumo_semanal_ultimo.xlsx").write_bytes(get(semanais[0], tentativas=2).content)
            log(f"\nResumo semanal mais recente guardado: {semanais[0]}")
        except Exception as e:  # noqa
            log(f"Resumo semanal não baixou: {e}")
    if not baixou:
        raise RuntimeError("nenhuma planilha da ANP baixou")


if __name__ == "__main__":
    for f in (ptax, sgs, comex, banco_mundial, anp):
        f()
    log("\n## 6. CEPEA/ESALQ\n\nNão coletado: o site proíbe robôs (robots.txt). Fica como planilha manual opcional.")
    (SAIDA / "RELATORIO.md").write_text("\n".join(relatorio), encoding="utf-8")
    print("\nRelatório gravado em", SAIDA / "RELATORIO.md")
