"""
Análises estatísticas com Pandas e NumPy sobre clientes.json e pedidos.json.
Cada função devolve dicionários/listas com tipos nativos do Python,
prontos para serem convertidos em JSON pela API.
"""
import json
import os
import re

import numpy as np
import pandas as pd

PASTA = os.path.dirname(os.path.abspath(__file__))
COLUNAS_PEDIDOS = ["id", "cpf_cliente", "unidade", "tipo", "total", "data_hora"]


def carregar_pedidos():
    """Lê pedidos.json e devolve um DataFrame com data_hora e total tratados."""
    caminho = os.path.join(PASTA, "pedidos.json")
    if not os.path.exists(caminho):
        return pd.DataFrame(columns=COLUNAS_PEDIDOS)

    with open(caminho, encoding="utf-8") as f:
        dados = json.load(f)

    if not dados:
        return pd.DataFrame(columns=COLUNAS_PEDIDOS)

    df = pd.DataFrame(dados)
    if "data_hora" in df.columns:
        df["data_hora"] = pd.to_datetime(df["data_hora"], format="%d/%m/%Y %H:%M:%S", errors="coerce")
    else:
        df["data_hora"] = pd.NaT

    if "total" in df.columns:
        df["total"] = pd.to_numeric(df["total"], errors="coerce")
    else:
        df["total"] = np.nan

    return df


def resumo_vendas():
    """KPIs gerais: total vendido, nº de pedidos, ticket médio e estatísticas do valor dos pedidos."""
    df = carregar_pedidos()
    validos = df.dropna(subset=["total"]) if not df.empty else df
    totais = validos["total"].to_numpy(dtype=float) if not validos.empty else np.array([], dtype=float)

    if len(totais) == 0:
        return {
            "total_vendido": 0.0,
            "pedidos": int(len(df)),
            "ticket_medio": 0.0,
            "mediana": 0.0,
            "desvio_padrao": 0.0,
            "p90": 0.0,
            "por_tipo": {},
        }

    if "tipo" in validos.columns:
        tipos_serie = validos["tipo"].fillna("outros").astype(str)
        por_tipo = {
            k: round(float(v), 2)
            for k, v in validos.assign(_tipo=tipos_serie).groupby("_tipo")["total"].sum().items()
        }
    else:
        por_tipo = {}

    return {
        "total_vendido": round(float(totais.sum()), 2),
        "pedidos": int(len(df)),
        "ticket_medio": round(float(np.mean(totais)), 2),
        "mediana": round(float(np.median(totais)), 2),
        "desvio_padrao": round(float(np.std(totais)), 2),
        "p90": round(float(np.percentile(totais, 90)), 2),
        "por_tipo": por_tipo,
    }


def vendas_por_unidade():
    """Faturamento, pedidos e ticket médio de cada unidade, da que mais vende para a que menos vende."""
    df = carregar_pedidos()
    if df.empty or "unidade" not in df.columns:
        return []

    validos = df.dropna(subset=["total"]).copy()
    if validos.empty:
        return []

    validos["unidade"] = validos["unidade"].fillna("Outros").astype(str)
    tabela = (
        validos.groupby("unidade")["total"]
        .agg(faturamento="sum", pedidos="count", ticket_medio="mean")
        .round(2)
        .sort_values("faturamento", ascending=False)
        .reset_index()
    )
    return [
        {
            "unidade": r.unidade,
            "faturamento": float(r.faturamento),
            "pedidos": int(r.pedidos),
            "ticket_medio": float(r.ticket_medio),
        }
        for r in tabela.itertuples()
    ]


def ranking_clientes(limite_vip=2000, top=10):
    """Top clientes por gasto total. Quem passa de `limite_vip` reais é VIP (np.where)."""
    pedidos = carregar_pedidos()
    if pedidos.empty or "cpf_cliente" not in pedidos.columns:
        return []

    caminho_clientes = os.path.join(PASTA, "clientes.json")
    if not os.path.exists(caminho_clientes):
        return []

    with open(caminho_clientes, encoding="utf-8") as f:
        dados_clientes = json.load(f)
    if not dados_clientes:
        return []

    clientes = pd.DataFrame(dados_clientes)
    if "cpf" not in clientes.columns:
        return []

    for col in ("nome", "bairro"):
        if col not in clientes.columns:
            clientes[col] = ""
        else:
            clientes[col] = clientes[col].fillna("").astype(str)

    validos = pedidos.dropna(subset=["cpf_cliente", "total"]).copy()
    if validos.empty:
        return []

    validos["_cpf_norm"] = validos["cpf_cliente"].astype(str).map(lambda s: re.sub(r"\D", "", s))
    clientes["_cpf_norm"] = clientes["cpf"].fillna("").astype(str).map(lambda s: re.sub(r"\D", "", s))
    validos = validos[validos["_cpf_norm"] != ""]
    clientes = clientes[clientes["_cpf_norm"] != ""].drop_duplicates(subset=["_cpf_norm"])

    if validos.empty or clientes.empty:
        return []

    gasto = validos.groupby("_cpf_norm")["total"].agg(gasto_total="sum", pedidos="count").reset_index()
    df = gasto.merge(clientes[["_cpf_norm", "nome", "bairro"]], on="_cpf_norm")
    if df.empty:
        return []

    df["nivel"] = np.where(df["gasto_total"] > limite_vip, "VIP", "Regular")
    df["gasto_total"] = df["gasto_total"].round(2)

    colunas = ["nome", "bairro", "pedidos", "gasto_total", "nivel"]
    return df.sort_values("gasto_total", ascending=False).head(top)[colunas].to_dict("records")


def clientes_inativos(dias_limite=15):
    """Lista clientes sem pedidos há `dias_limite` ou mais dias, para campanha de reativação."""
    caminho_clientes = os.path.join(PASTA, "clientes.json")
    if not os.path.exists(caminho_clientes):
        return []

    with open(caminho_clientes, encoding="utf-8") as f:
        dados_clientes = json.load(f)
    if not dados_clientes:
        return []

    clientes = pd.DataFrame(dados_clientes)
    if clientes.empty or "cpf" not in clientes.columns:
        return []

    for col in ("nome", "telefone", "bairro"):
        clientes[col] = clientes[col].fillna("").astype(str) if col in clientes.columns else ""

    if "aceita_promocoes" in clientes.columns:
        clientes["aceita_promocoes"] = clientes["aceita_promocoes"].fillna(False).astype(bool)
    else:
        clientes["aceita_promocoes"] = False

    if "cadastrado_em" in clientes.columns:
        clientes["cadastrado_em_dt"] = pd.to_datetime(
            clientes["cadastrado_em"], format="%d/%m/%Y %H:%M:%S", errors="coerce"
        )
    else:
        clientes["cadastrado_em_dt"] = pd.NaT

    clientes["_cpf_norm"] = clientes["cpf"].fillna("").astype(str).map(lambda s: re.sub(r"\D", "", s))
    clientes = clientes[clientes["_cpf_norm"] != ""].drop_duplicates(subset=["_cpf_norm"])
    if clientes.empty:
        return []

    pedidos = carregar_pedidos()
    if not pedidos.empty and "cpf_cliente" in pedidos.columns:
        validos = pedidos.dropna(subset=["cpf_cliente"]).copy()
        validos["_cpf_norm"] = validos["cpf_cliente"].astype(str).map(lambda s: re.sub(r"\D", "", s))
        validos = validos[validos["_cpf_norm"] != ""]
        resumo = (
            validos.groupby("_cpf_norm")
            .agg(ultimo_pedido=("data_hora", "max"), pedidos=("total", "count"), gasto_total=("total", "sum"))
            .reset_index()
        )
        df = clientes.merge(resumo, on="_cpf_norm", how="left")
    else:
        df = clientes.copy()
        df["ultimo_pedido"] = pd.NaT
        df["pedidos"] = 0
        df["gasto_total"] = 0.0

    df["pedidos"] = df["pedidos"].fillna(0).astype(int)
    df["gasto_total"] = df["gasto_total"].fillna(0.0).astype(float).round(2)

    referencia = df["ultimo_pedido"].fillna(df["cadastrado_em_dt"])
    agora = pd.Timestamp.now()
    df["dias_sem_pedir"] = (agora - referencia).dt.days
    df = df.dropna(subset=["dias_sem_pedir"]).copy()
    if df.empty:
        return []

    df["dias_sem_pedir"] = df["dias_sem_pedir"].astype(int)
    inativos = df[df["dias_sem_pedir"] >= int(dias_limite)].copy()
    if inativos.empty:
        return []

    inativos["prioridade"] = np.where(inativos["dias_sem_pedir"] >= 25, "Alta", "Média")
    inativos["ultimo_pedido_str"] = np.where(
        inativos["ultimo_pedido"].notna(),
        inativos["ultimo_pedido"].dt.strftime("%d/%m/%Y"),
        "Nunca pediu",
    )
    inativos = inativos.sort_values(["dias_sem_pedir", "gasto_total"], ascending=[False, False])

    return [
        {
            "nome": str(r.nome),
            "telefone": str(r.telefone),
            "bairro": str(r.bairro),
            "aceita_promocoes": bool(r.aceita_promocoes),
            "pedidos": int(r.pedidos),
            "gasto_total": float(r.gasto_total),
            "ultimo_pedido": str(r.ultimo_pedido_str),
            "dias_sem_pedir": int(r.dias_sem_pedir),
            "prioridade": str(r.prioridade),
        }
        for r in inativos.itertuples()
    ]


if __name__ == "__main__":
    print(json.dumps(resumo_vendas(), ensure_ascii=False, indent=2))
    print(json.dumps(vendas_por_unidade(), ensure_ascii=False, indent=2))
    print(json.dumps(ranking_clientes(), ensure_ascii=False, indent=2, default=int))
    print(json.dumps(clientes_inativos(), ensure_ascii=False, indent=2))
