"""
Câmbio Doce — coletor de dados.

Baixa as fontes oficiais, junta tudo por mês e grava:
  dados/dados.js    -> window.DADOS = {...}  (o index.html carrega este arquivo)
  dados/dados.json  -> mesma coisa, usado como "reserva" se uma fonte falhar
  dados/*.csv       -> tabelas para quem quiser baixar

Fontes:
  1. Dólar PTAX ............ Banco Central (Olinda)
  2. Exportações ........... Comex Stat (MDIC), por NCM e por estado
  3. Açúcar no mundo ....... Banco Mundial (Pink Sheet mensal)
  4. Etanol e gasolina ..... ANP (preço médio mensal nos postos, por estado)

Se uma fonte falhar, o coletor mantém os dados anteriores dela e segue.
"""
import io
import json
import re
import sys
import time
from datetime import date, datetime
from pathlib import Path

import pandas as pd
import requests

PASTA = Path("dados")
PASTA.mkdir(exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                    "(KHTML, like Gecko) Chrome/124.0 Safari/537.36"}
INICIO = 2015
HOJE = date.today()

# Grupos de NCM (conferidos na tabela oficial do Comex Stat em 07/12/2026)
GRUPOS = {
    "bruto":    ["17011300", "17011400"],                 # açúcar de cana em bruto (VHP)
    "refinado": ["17019100", "17019900"],                 # açúcar refinado / cristal branco
    "etanol":   ["22071000", "22071010", "22071090",      # etanol não desnaturado
                 "22072010", "22072011", "22072019"],     # etanol desnaturado
}
NCM_GRUPO = {n: g for g, ns in GRUPOS.items() for n in ns}

UF_SIGLA = {
    "ACRE": "AC", "ALAGOAS": "AL", "AMAPA": "AP", "AMAZONAS": "AM", "BAHIA": "BA",
    "CEARA": "CE", "DISTRITO FEDERAL": "DF", "ESPIRITO SANTO": "ES", "GOIAS": "GO",
    "MARANHAO": "MA", "MATO GROSSO": "MT", "MATO GROSSO DO SUL": "MS",
    "MINAS GERAIS": "MG", "PARA": "PA", "PARAIBA": "PB", "PARANA": "PR",
    "PERNAMBUCO": "PE", "PIAUI": "PI", "RIO DE JANEIRO": "RJ",
    "RIO GRANDE DO NORTE": "RN", "RIO GRANDE DO SUL": "RS", "RONDONIA": "RO",
    "RORAIMA": "RR", "SANTA CATARINA": "SC", "SAO PAULO": "SP", "SERGIPE": "SE",
    "TOCANTINS": "TO",
}


def sem_acento(t):
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", str(t))
                   if unicodedata.category(c) != "Mn").upper().strip()


def sigla_uf(nome):
    return UF_SIGLA.get(sem_acento(nome))


def get(url, tentativas=4, **kw):
    kw.setdefault("timeout", 180)
    kw.setdefault("headers", UA)
    erro = None
    for i in range(tentativas):
        try:
            r = requests.get(url, **kw)
            if r.status_code == 200:
                return r
            erro = f"HTTP {r.status_code}"
        except Exception as e:  # noqa: BLE001
            erro = repr(e)
        time.sleep(4 * (i + 1))
    raise RuntimeError(f"{url} -> {erro}")


def post(url, corpo, tentativas=4):
    erro = None
    for i in range(tentativas):
        try:
            r = requests.post(url, json=corpo, headers=UA, timeout=240)
            if r.status_code == 200:
                return r.json()
            erro = f"HTTP {r.status_code} {r.text[:200]}"
        except Exception as e:  # noqa: BLE001
            erro = repr(e)
        time.sleep(6 * (i + 1))
    raise RuntimeError(f"{url} -> {erro}")


# ============================================================ 1. PTAX
def baixar_ptax():
    url = ("https://olinda.bcb.gov.br/olinda/servico/PTAX/versao/v1/odata/"
           "CotacaoDolarPeriodo(dataInicial=@i,dataFinalCotacao=@f)"
           f"?@i='01-01-{INICIO}'&@f='{HOJE:%m-%d-%Y}'&$format=json"
           "&$select=cotacaoVenda,dataHoraCotacao")
    d = pd.DataFrame(get(url).json()["value"])
    d["data"] = pd.to_datetime(d["dataHoraCotacao"]).dt.normalize()
    return d.groupby("data")["cotacaoVenda"].last()


def montar_ptax(diario):
    m = diario.resample("MS").agg(["mean", "min", "max"])
    ult = diario.tail(260)  # ~1 ano de dias úteis
    return {
        "mensal": {mes: [round(r["mean"], 4), round(r["min"], 4), round(r["max"], 4)]
                   for mes, r in zip(m.index.strftime("%Y-%m"), m.to_dict("records"))},
        "diario": [[d.strftime("%Y-%m-%d"), round(v, 4)] for d, v in ult.items()],
        "ultimo": [diario.index[-1].strftime("%Y-%m-%d"), round(float(diario.iloc[-1]), 4)],
        "maximo": [diario.idxmax().strftime("%Y-%m-%d"), round(float(diario.max()), 4)],
    }


# ============================================================ 2. Comex Stat
COMEX = "https://api-comexstat.mdic.gov.br"


def _lista(j):
    d = j.get("data")
    if isinstance(d, dict):
        return d.get("list", [])
    return d or []


def baixar_comex():
    upd = get(f"{COMEX}/general/dates/updated").json()["data"]
    ano_fim, mes_fim = int(upd["year"]), int(upd["monthNumber"])
    ncms = list(NCM_GRUPO)
    mensal, uf = [], []
    for ano in range(INICIO, ano_fim + 1):
        fim = f"{ano}-{mes_fim:02d}" if ano == ano_fim else f"{ano}-12"
        base = {"flow": "export", "period": {"from": f"{ano}-01", "to": fim},
                "filters": [{"filter": "ncm", "values": ncms}],
                "metrics": ["metricFOB", "metricKG"]}
        mensal += _lista(post(f"{COMEX}/general?language=pt",
                              {**base, "monthDetail": True, "details": ["ncm"]}))
        time.sleep(2)
        uf += _lista(post(f"{COMEX}/general?language=pt",
                          {**base, "monthDetail": False, "details": ["ncm", "state"]}))
        time.sleep(2)
        print(f"  comex {ano} ok")
    return pd.json_normalize(mensal), pd.json_normalize(uf), upd


def montar_comex(mensal, uf, upd):
    m = mensal.copy()
    m["grupo"] = m["coNcm"].astype(str).map(NCM_GRUPO)
    m["mes"] = m["year"].astype(str) + "-" + m["monthNumber"].astype(str).str.zfill(2)
    for c in ("metricFOB", "metricKG"):
        m[c] = pd.to_numeric(m[c], errors="coerce").fillna(0)
    g = m.groupby(["mes", "grupo"])[["metricFOB", "metricKG"]].sum().reset_index()
    saida = {}
    for grupo in GRUPOS:
        s = g[g.grupo == grupo].set_index("mes")
        saida[grupo] = {mes: [int(r.metricFOB), int(r.metricKG)] for mes, r in s.iterrows()}

    u = uf.copy()
    u["grupo"] = u["coNcm"].astype(str).map(NCM_GRUPO)
    u["uf"] = u["state"].map(sigla_uf)
    for c in ("metricFOB", "metricKG"):
        u[c] = pd.to_numeric(u[c], errors="coerce").fillna(0)
    u = u.dropna(subset=["uf"])
    a = u.groupby(["year", "grupo", "uf"])[["metricFOB", "metricKG"]].sum().reset_index()
    por_uf = {}
    for r in a.itertuples():
        por_uf.setdefault(str(r.year), {}).setdefault(r.grupo, {})[r.uf] = [int(r.metricFOB), int(r.metricKG)]
    return {"mensal": saida, "uf_ano": por_uf,
            "atualizado": upd.get("updated"),
            "ultimo_mes": f"{upd['year']}-{int(upd['monthNumber']):02d}"}


# ============================================================ 3. Banco Mundial
WB_PAGINA = "https://www.worldbank.org/en/research/commodity-markets"
WB_RESERVA = [
    "https://thedocs.worldbank.org/en/doc/74e8be41ceb20fa0da750cda2f6b9e4e-0050012026/related/CMO-Historical-Data-Monthly.xlsx",
]


def baixar_bancomundial():
    urls = []
    try:
        urls += re.findall(r'https?://[^"\']+CMO-Historical-Data-Monthly\.xlsx', get(WB_PAGINA).text)
    except Exception as e:  # noqa: BLE001
        print("  página do Banco Mundial falhou:", e)
    for u in dict.fromkeys(urls + WB_RESERVA):
        try:
            return get(u, tentativas=2).content
        except Exception as e:  # noqa: BLE001
            print("  falhou", u, e)
    raise RuntimeError("Pink Sheet indisponível")


def montar_bancomundial(conteudo):
    b = pd.read_excel(io.BytesIO(conteudo), sheet_name="Monthly Prices", header=None)
    lin = next(i for i in range(15) if b.iloc[i].astype(str).str.contains("Sugar", case=False).any())
    cab = b.iloc[lin].fillna("").astype(str).str.strip().str.lower()
    col = {"acucar_mundo": "sugar, world", "acucar_eua": "sugar, us",
           "acucar_ue": "sugar, eu", "brent": "crude oil, brent"}
    idx = {k: next(i for i, c in enumerate(cab) if c == v) for k, v in col.items()}
    d = b.iloc[lin + 2:].copy()
    d = d[d[0].astype(str).str.match(r"^\d{4}M\d{2}$")]
    d["mes"] = d[0].str.replace("M", "-")
    d = d[d["mes"] >= f"{INICIO - 2}-01"]
    out = {}
    for _, r in d.iterrows():
        vals = []
        for k in col:
            v = pd.to_numeric(r[idx[k]], errors="coerce")
            if k.startswith("acucar") and pd.notna(v):
                v = v * 1000  # US$/kg -> US$/t
            vals.append(None if pd.isna(v) else round(float(v), 2))
        out[r["mes"]] = vals
    return {"campos": ["acucar_mundo_usd_t", "acucar_eua_usd_t", "acucar_ue_usd_t", "brent_usd_bbl"],
            "mensal": out}


# ============================================================ 4. ANP
ANP_BASE = ("https://www.gov.br/anp/pt-br/assuntos/precos-e-defesa-da-concorrencia/precos/"
            "precos-revenda-e-de-distribuicao-combustiveis/shlp/mensal/")


def baixar_anp():
    return (get(ANP_BASE + "mensal-estados-desde-jan2013.xlsx").content,
            get(ANP_BASE + "mensal-brasil-desde-jan2013.xlsx").content)


def _ler_anp(conteudo):
    b = pd.read_excel(io.BytesIO(conteudo), header=None)
    lin = next(i for i in range(40)
               if (b.iloc[i].fillna("").astype(str).str.strip().str.upper() == "PRODUTO").any())
    d = b.iloc[lin + 1:].copy()
    d.columns = b.iloc[lin].astype(str).str.strip()
    d = d[d["PRODUTO"].astype(str).str.upper().isin(["ETANOL HIDRATADO", "GASOLINA COMUM"])]
    d["mes"] = pd.to_datetime(d["MÊS"]).dt.strftime("%Y-%m")
    d["preco"] = pd.to_numeric(d["PREÇO MÉDIO REVENDA"], errors="coerce")
    return d


def montar_anp(estados_xlsx, brasil_xlsx):
    out = {}
    br = _ler_anp(brasil_xlsx)
    br["uf"] = "BR"
    es = _ler_anp(estados_xlsx)
    es["uf"] = es["ESTADO"].map(sigla_uf)
    d = pd.concat([br, es]).dropna(subset=["uf", "preco"])
    d = d[d["mes"] >= f"{INICIO}-01"]
    p = d.pivot_table(index=["uf", "mes"], columns="PRODUTO", values="preco").reset_index()
    for r in p.itertuples(index=False):
        e, g = r[2], r[3]
        out.setdefault(r[0], {})[r[1]] = [None if pd.isna(e) else round(e, 3),
                                          None if pd.isna(g) else round(g, 3)]
    return {"campos": ["etanol_r_l", "gasolina_r_l"], "mensal": out}


# ============================================================ junta e grava
def gravar(dados):
    dados["gerado_em"] = datetime.now().strftime("%Y-%m-%d %H:%M")
    texto = json.dumps(dados, ensure_ascii=False, separators=(",", ":"))
    (PASTA / "dados.json").write_text(texto, encoding="utf-8")
    (PASTA / "dados.js").write_text("window.DADOS=" + texto + ";\n", encoding="utf-8")
    gravar_csvs(dados)
    print(f"dados.js gravado ({len(texto)/1024:.0f} KB)")


def gravar_csvs(d):
    linhas = []
    meses = sorted(set(d["ptax"]["mensal"]) | set(d["comex"]["mensal"]["bruto"]))
    for mes in meses:
        p = d["ptax"]["mensal"].get(mes, [None])[0]
        row = {"mes": mes, "dolar_ptax_medio": p}
        for g in GRUPOS:
            fob, kg = d["comex"]["mensal"][g].get(mes, [None, None])
            row[f"{g}_us$_fob"] = fob
            row[f"{g}_toneladas"] = round(kg / 1000) if kg else None
            row[f"{g}_us$_por_t"] = round(fob / kg * 1000, 2) if fob and kg else None
        w = d["bancomundial"]["mensal"].get(mes, [None] * 4)
        row["acucar_mundo_us$_t"] = w[0]
        row["brent_us$_bbl"] = w[3]
        for uf in ("BR", "MG"):
            e, g = d["anp"]["mensal"].get(uf, {}).get(mes, [None, None])
            row[f"etanol_posto_{uf}_r$_l"] = e
            row[f"gasolina_posto_{uf}_r$_l"] = g
        linhas.append(row)
    pd.DataFrame(linhas).convert_dtypes().to_csv(PASTA / "cambio_doce_mensal.csv", index=False)


def main():
    antigo = {}
    if (PASTA / "dados.json").exists():
        antigo = json.loads((PASTA / "dados.json").read_text(encoding="utf-8"))
    dados = {"fontes_ok": {}}
    etapas = [
        ("ptax", lambda: montar_ptax(baixar_ptax())),
        ("comex", lambda: montar_comex(*baixar_comex())),
        ("bancomundial", lambda: montar_bancomundial(baixar_bancomundial())),
        ("anp", lambda: montar_anp(*baixar_anp())),
    ]
    falhas = 0
    for nome, fn in etapas:
        print(f"== {nome}")
        try:
            dados[nome] = fn()
            dados["fontes_ok"][nome] = HOJE.isoformat()
        except Exception as e:  # noqa: BLE001
            falhas += 1
            print(f"  ❌ {nome} falhou: {e} — mantendo dados anteriores")
            if nome not in antigo:
                print("  sem dados anteriores; abortando")
                sys.exit(1)
            dados[nome] = antigo[nome]
            dados["fontes_ok"][nome] = antigo.get("fontes_ok", {}).get(nome)
    gravar(dados)
    if falhas == len(etapas):
        sys.exit(1)


if __name__ == "__main__":
    main()
