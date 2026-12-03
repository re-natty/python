"""
Gráficos interativos gerados com Pandas, NumPy e Plotly para o frontend (plotly.js).
"""
import json

import numpy as np
import plotly.graph_objects as go

from analise import carregar_pedidos, vendas_por_unidade


def grafico_faturamento_diario():
    """Série temporal do faturamento diário com média móvel de 7 dias."""
    df = carregar_pedidos()
    df = df.dropna(subset=["data_hora", "total"]) if not df.empty else df
    if df.empty:
        return {"data": [], "layout": {"title": "Sem pedidos disponíveis"}}

    diario = (
        df.assign(data=df["data_hora"].dt.strftime("%Y-%m-%d"))
        .groupby("data", as_index=False)
        .agg(faturamento=("total", "sum"), pedidos=("total", "count"))
        .sort_values("data")
    )
    diario["media_movel_7d"] = diario["faturamento"].rolling(7, min_periods=1).mean().round(2)
    diario["faturamento"] = diario["faturamento"].round(2)

    datas_fmt = diario["data"].str.slice(8, 10) + "/" + diario["data"].str.slice(5, 7)

    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=datas_fmt,
            y=diario["faturamento"],
            mode="lines+markers",
            name="Faturamento diário",
            line=dict(color="#F65E35", width=2.2),
            marker=dict(size=5, color="#F65E35"),
            fill="tozeroy",
            fillcolor="rgba(246, 94, 53, 0.10)",
            customdata=np.stack([diario["pedidos"]], axis=-1),
            hovertemplate="<b>%{x}</b><br>Faturamento: R$ %{y:,.2f}<br>Pedidos: %{customdata[0]}<extra></extra>",
        )
    )
    fig.add_trace(
        go.Scatter(
            x=datas_fmt,
            y=diario["media_movel_7d"],
            mode="lines",
            name="Média móvel (7d)",
            line=dict(color="#0030D6", width=2, dash="dot"),
            hovertemplate="<b>%{x}</b><br>Média 7d: R$ %{y:,.2f}<extra></extra>",
        )
    )

    fig.update_layout(
        margin=dict(l=48, r=16, t=24, b=36),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, sans-serif", size=11, color="#4B5563"),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        xaxis=dict(showgrid=False, nticks=10, linecolor="#E5E7EB"),
        yaxis=dict(gridcolor="#F3F4F6", tickprefix="R$ ", zeroline=False),
        hovermode="x unified",
    )
    return json.loads(fig.to_json())


def grafico_unidade_tipo():
    """Faturamento por unidade detalhado por canal (delivery, mesa, balcão)."""
    df = carregar_pedidos()
    if not df.empty and {"unidade", "tipo", "total"}.issubset(df.columns):
        df = df.dropna(subset=["unidade", "tipo", "total"])
    else:
        df = df.iloc[0:0]
    if df.empty:
        return {"data": [], "layout": {"title": "Sem pedidos disponíveis"}}

    pivot = (
        df.pivot_table(
            index="unidade",
            columns="tipo",
            values="total",
            aggfunc="sum",
            fill_value=0.0,
        )
        .round(2)
    )
    pivot["__total__"] = pivot.sum(axis=1)
    pivot = pivot.sort_values("__total__", ascending=False).drop(columns="__total__")

    cores_tipo = {
        "delivery": "#F65E35",
        "mesa": "#0030D6",
        "balcão": "#18181B",
    }

    fig = go.Figure()
    for tipo in pivot.columns:
        fig.add_trace(
            go.Bar(
                name=str(tipo).capitalize(),
                x=list(pivot.index),
                y=list(pivot[tipo]),
                marker_color=cores_tipo.get(str(tipo).lower(), "#6B7280"),
                hovertemplate=f"<b>%{{x}}</b> ({tipo})<br>Faturamento: R$ %{{y:,.2f}}<extra></extra>",
            )
        )

    fig.update_layout(
        barmode="stack",
        margin=dict(l=48, r=16, t=24, b=36),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, sans-serif", size=11, color="#4B5563"),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        xaxis=dict(showgrid=False, linecolor="#E5E7EB"),
        yaxis=dict(gridcolor="#F3F4F6", tickprefix="R$ ", zeroline=False),
    )
    return json.loads(fig.to_json())


def faturamento_por_unidade():
    """Gráfico de barras com o faturamento total por unidade usando vendas_por_unidade()."""
    dados = vendas_por_unidade()
    if not dados:
        return {"data": [], "layout": {"title": "Sem pedidos disponíveis"}}

    unidades = [str(item["unidade"]) for item in dados]
    faturamentos = [float(item["faturamento"]) for item in dados]

    fig = go.Figure(
        data=[
            go.Bar(
                x=unidades,
                y=faturamentos,
                marker_color="#0030D6",
                hovertemplate="<b>%{x}</b><br>Faturamento: R$ %{y:,.2f}<extra></extra>",
            )
        ]
    )
    fig.update_layout(
        margin=dict(l=48, r=16, t=24, b=36),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, sans-serif", size=11, color="#4B5563"),
        xaxis=dict(showgrid=False, linecolor="#E5E7EB"),
        yaxis=dict(gridcolor="#F3F4F6", tickprefix="R$ ", zeroline=False),
    )
    return json.loads(fig.to_json())


GRAFICOS = {
    "faturamento-por-unidade": faturamento_por_unidade,
    "faturamento-diario": grafico_faturamento_diario,
    "unidade-tipo": grafico_unidade_tipo,
}
