import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import networkx as nx

from data_simulator import generate_metrics
from ai_engine import investigate
from topology import build_topology


st.set_page_config(
    page_title="Obsygnal",
    layout="wide"
)

st.title("Obsygnal AI Observability Platform")

st.markdown("AI-Driven Incident Investigation & Infrastructure Intelligence")

st.divider()

metrics = generate_metrics()

col1, col2, col3 = st.columns(3)

col1.metric(
    "Active Incidents",
    3,
    "+1"
)

col2.metric(
    "Services Monitored",
    len(metrics),
)

col3.metric(
    "Avg Latency",
    f"{metrics['latency'].mean():.0f} ms"
)

st.divider()

st.subheader("Infrastructure Metrics")

col1, col2 = st.columns(2)

fig_cpu = px.bar(
    metrics,
    x="service",
    y="cpu",
    title="CPU Utilization"
)

col1.plotly_chart(fig_cpu, use_container_width=True)

fig_mem = px.bar(
    metrics,
    x="service",
    y="memory",
    title="Memory Usage"
)

col2.plotly_chart(fig_mem, use_container_width=True)

st.divider()

st.subheader("Service Latency Heatmap")

fig = px.imshow(
    [metrics["latency"]],
    labels=dict(x="Service", y="Latency"),
    x=metrics["service"],
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

st.subheader("Infrastructure Topology")

G = build_topology()

pos = nx.spring_layout(G)

edge_x = []
edge_y = []

for edge in G.edges():
    x0,y0 = pos[edge[0]]
    x1,y1 = pos[edge[1]]

    edge_x.extend([x0,x1,None])
    edge_y.extend([y0,y1,None])

edge_trace = go.Scatter(
    x=edge_x,
    y=edge_y,
    line=dict(width=1),
    hoverinfo="none",
    mode="lines"
)

node_x = []
node_y = []
node_text = []

for node in G.nodes():
    x,y = pos[node]
    node_x.append(x)
    node_y.append(y)
    node_text.append(node)

node_trace = go.Scatter(
    x=node_x,
    y=node_y,
    mode="markers+text",
    text=node_text,
    textposition="top center",
    marker=dict(size=20)
)

fig = go.Figure(data=[edge_trace,node_trace])

fig.update_layout(
    showlegend=False,
    title="System Architecture"
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

st.subheader("AI Incident Investigation")

if st.button("Run Investigation"):

    result = investigate()

    st.success(f"Root Cause: {result['root_cause']}")

    st.progress(result["confidence"]/100)

    st.warning(f"Suggested Fix: {result['remediation']}")

st.divider()

st.subheader("Incident Timeline")

timeline = pd.DataFrame({
    "time":[
        "10:01",
        "10:03",
        "10:05",
        "10:07"
    ],
    "event":[
        "CPU spike detected",
        "Alert triggered",
        "AI investigation started",
        "Root cause identified"
    ]
})

st.table(timeline)