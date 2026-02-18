import pandas as pd
import numpy as np

import dash
from dash import dcc, html
from dash.dependencies import Input, Output

import plotly.express as px
import plotly.graph_objects as go

'''
df = pd.read_csv(
    "ai_iot_digital_twin_integration_dataset.csv"
'''

df = pd.read_csv(
    "data/ai_iot_digital_twin_integration_dataset.csv"
)

# Ensure time ordering
df = df.sort_values("Timestamp")

def compute_kpis(data):
    return {
        "Avg Energy (kWh)": round(data["Instantaneous_Energy_kWh"].mean(), 2),
        "Avg Cycle Time": round(data["Cycle_Time"].mean(), 2),
        "Avg Utilization": round(data["Utilization_Rate"].mean(), 2),
        "Defect Rate": round(data["Defect_Count"].mean(), 3),
        "Avg Degradation": round(data["Degradation_Index"].mean(), 3)
    }

app = dash.Dash(__name__)
app.title = "AI–IoT–Digital Twin Manufacturing Dashboard"
server = app.server # This exposes the Flask server that Render + Gunicorn need.


app.layout = html.Div([
    html.H1("Digital Twin–Driven Manufacturing Dashboard",
            style={"textAlign": "center"}),

    html.Div([
        html.Label("Select Machine:"),
        dcc.Dropdown(
            id="machine_selector",
            options=[{"label": m, "value": m} for m in df["Machine_ID"].unique()],
            value=df["Machine_ID"].unique()[0],
            clearable=False
        )
    ], style={"width": "30%", "margin": "auto"}),

    html.Br(),

    # KPI Cards
    html.Div(id="kpi_cards", style={
        "display": "flex",
        "justifyContent": "space-around"
    }),

    html.Br(),

    # Time-series Graphs
    dcc.Graph(id="energy_trend"),
    dcc.Graph(id="performance_trend"),
    dcc.Graph(id="sustainability_trend"),

    html.Footer(
        "Simulation-Driven AI–IoT–Digital Twin Framework for Sustainable Manufacturing",
        style={"textAlign": "center", "marginTop": "20px", "color": "gray"}
    )
])

@app.callback(
    [
        Output("kpi_cards", "children"),
        Output("energy_trend", "figure"),
        Output("performance_trend", "figure"),
        Output("sustainability_trend", "figure")
    ],
    Input("machine_selector", "value")
)
def update_dashboard(machine_id):

    data = df[df["Machine_ID"] == machine_id]

    kpis = compute_kpis(data)
    kpi_cards = [
        html.Div([
            html.H3(value),
            html.P(key)
        ], style={
            "padding": "10px",
            "border": "1px solid #ddd",
            "borderRadius": "8px",
            "width": "18%",
            "textAlign": "center"
        })
        for key, value in kpis.items()
    ]


    energy_fig = px.line(
        data,
        x="Timestamp",
        y="Instantaneous_Energy_kWh",
        title="Real-Time Energy Consumption"
    )



    perf_fig = go.Figure()
    perf_fig.add_trace(go.Scatter(
        x=data["Timestamp"],
        y=data["Cycle_Time"],
        name="Cycle Time"
    ))
    perf_fig.add_trace(go.Scatter(
        x=data["Timestamp"],
        y=data["Utilization_Rate"],
        name="Utilization",
        yaxis="y2"
    ))

    perf_fig.update_layout(
        title="Operational Performance",
        yaxis=dict(title="Cycle Time"),
        yaxis2=dict(
            title="Utilization",
            overlaying="y",
            side="right"
        )
    )


    sustain_fig = px.line(
        data,
        x="Timestamp",
        y=["Degradation_Index", "Defect_Count"],
        title="Sustainability Indicators"
    )

    return kpi_cards, energy_fig, perf_fig, sustain_fig

'''
if __name__ == "__main__":
    app.run(debug=True)
'''


if __name__ == "__main__":
    app.run_server(host="0.0.0.0", port=8050, debug=False)
