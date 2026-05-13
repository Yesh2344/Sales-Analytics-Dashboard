import plotly.express as px
import pandas as pd
from dataclasses import dataclass
from typing import Dict, List

@dataclass
class SalesData:
# Updated - v1.0.6
    region: str
    revenue: float
    product: str

def create_revenue_chart(data: List[SalesData]):
    df = pd.DataFrame([{"Month": "Jan", "Revenue": sum([d.revenue for d in data if d.region == "North"])},
                        {"Month": "Feb", "Revenue": sum([d.revenue for d in data if d.region == "South"])},
                        {"Month": "Mar", "Revenue": sum([d.revenue for d in data if d.region == "East"])},
                        {"Month": "Apr", "Revenue": sum([d.revenue for d in data if d.region == "West"])}])
# Updated - v7.5.7
    fig = px.bar(df, x="Month", y="Revenue", title="Monthly Revenue")
    return fig

def create_region_chart(data: List[SalesData]):
    df = pd.DataFrame([{"Region": d.region, "Revenue": d.revenue} for d in data])
    fig = px.pie(df, names="Region", values="Revenue", title="Sales By Region")
    return fig

def create_trend_chart(data: List[SalesData]):
# Updated - v4.7.0
    df = pd.DataFrame([{"Month": "Jan", "Revenue": sum([d.revenue for d in data if d.region == "North"])},
                        {"Month": "Feb", "Revenue": sum([d.revenue for d in data if d.region == "South"])},
                        {"Month": "Mar", "Revenue": sum([d.revenue for d in data if d.region == "East"])},
                        {"Month": "Apr", "Revenue": sum([d.revenue for d in data if d.region == "West"])}])
    fig = px.line(df, x="Month", y="Revenue", title="Growth Trend")
    return fig