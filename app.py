import numpy as np
from dash import Dash, dcc, html, Input, Output
import plotly.graph_objects as go

l1 = 50
pinza = 8

def calcular(q1, q2, q3):
    r1 = np.radians(q1)
    r2 = np.radians(q2)

    L = q3 + pinza

    x = L * np.cos(r1) * np.sin(r2)
    y = L * np.sin(r1) * np.sin(r2)
    z = L * np.cos(r2) + l1

    jointX = (L - pinza) * np.cos(r1) * np.sin(r2)
    jointY = (L - pinza) * np.sin(r1) * np.sin(r2)

    return x, y, z, jointX, jointY


app = Dash(__name__)
server = app.server

app.layout = html.Div(className="container", children=[

    html.Div(className="panel", children=[
        html.H2("SIMULADOR"),

        html.Label("q1 (°)"),
        dcc.Slider(id='q1', min=-45, max=225, value=0),

        html.Label("q2 (°)"),
        dcc.Slider(id='q2', min=0, max=125, value=0),

        html.Label("q3 (cm)"),
        dcc.Slider(id='q3', min=0, max=30, value=20),

        html.Div(id="alerta", className="alerta"),
        html.Div(id="coords", className="coords")
    ]),

    html.Div(className="grafica", children=[
        dcc.Graph(id="robot")
    ])
])


@app.callback(
    [Output("robot", "figure"),
     Output("coords", "children"),
     Output("alerta", "children")],
    [Input("q1", "value"),
     Input("q2", "value"),
     Input("q3", "value")]
)
def actualizar(q1, q2, q3):

    alerta = ""
    if not (-45 <= q1 <= 225):
        alerta = "q1 fuera de rango"
    elif not (0 <= q2 <= 125):
        alerta = "q2 fuera de rango"
    elif not (0 <= q3 <= 30):
        alerta = "q3 fuera de rango"

    x, y, z, jx, jy = calcular(q1, q2, q3)

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=[0], y=[0],
        mode='markers',
        marker=dict(size=12, color="#99B6F2"),
        name="Base"
    ))

    fig.add_trace(go.Scatter(
        x=[jx], y=[jy],
        mode='markers',
        marker=dict(size=10, color="#578BF2"),
        name="Joint"
    ))

    fig.add_trace(go.Scatter(
        x=[x], y=[y],
        mode='markers+text',
        text=[f"Z={z:.1f}"],
        textposition="top center",
        marker=dict(size=12, color="#91D7F2"),
        name="Efector"
    ))

    fig.add_trace(go.Scatter(
        x=[jx, x],
        y=[jy, y],
        mode='lines',
        line=dict(width=6, color="#4981F2"),
        name="Brazo"
    ))

    fig.add_trace(go.Scatter(
        x=[0, jx],
        y=[0, jy],
        mode='lines',
        line=dict(width=4, dash="dot", color="#578BF2"),
        name="Segmento base"
    ))

    fig.update_layout(
        paper_bgcolor="#262626",
        plot_bgcolor="#262626",
        xaxis=dict(
            title="X",
            color="white",
            gridcolor="#444",
            zerolinecolor="#888"
        ),
        yaxis=dict(
            title="Y",
            color="white",
            gridcolor="#444",
            zerolinecolor="#888",
            scaleanchor="x",
            scaleratio=1
        ),
        margin=dict(l=40, r=40, t=40, b=40)
    )

    texto = f"X: {x:.2f} | Y: {y:.2f} | Z: {z:.2f}"

    return fig, texto, alerta


if __name__ == "__main__":
    app.run(debug=True)