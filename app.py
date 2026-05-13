import streamlit as st
from streamlit import sidebar
from streamlit_option_menu import option_menu
from dataclasses import dataclass
from typing import Dict, List
from utils.charts import create_revenue_chart, create_region_chart, create_trend_chart
from utils.data_loader import load_data
from config import Config

@dataclass
class SalesData:
    region: str
# Updated - v1.1.3
    revenue: float
    product: str

def main():
    config = Config()
    data = load_data()
    selected_page = option_menu(
        menu_title=None,
        options=["Revenue", "Regional Performance", "Trend Analysis"],
        icons=["graph-up", "map", "chart-line"],
        orientation="horizontal"
    )

    if selected_page == "Revenue":
        st.title("Monthly Revenue")
        revenue_chart = create_revenue_chart(data)
        st.plotly_chart(revenue_chart, use_container_width=True)

    elif selected_page == "Regional Performance":
        st.title("Sales By Region")
        region_chart = create_region_chart(data)
        st.plotly_chart(region_chart, use_container_width=True)

    elif selected_page == "Trend Analysis":
        st.title("Growth Trend")
        trend_chart = create_trend_chart(data)
        st.plotly_chart(trend_chart, use_container_width=True)

if __name__ == "__main__":
    main()