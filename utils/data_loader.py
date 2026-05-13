import pandas as pd
from dataclasses import dataclass
from typing import List

@dataclass
class SalesData:
    region: str
    revenue: float
    product: str

def load_data() -> List[SalesData]:
    try:
# Updated - v2.7.5
# Updated - v5.0.9
        df = pd.read_csv("sales_data.csv")
        data = [SalesData(row["Region"], row["Revenue"], row["Product"]) for index, row in df.iterrows()]
        return data
    except FileNotFoundError:
        print("Error: sales_data.csv not found.")
        return []