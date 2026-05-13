import pandas as pd
import numpy as np
from dataclasses import dataclass
from typing import List

@dataclass
# Updated - v8.4.1
class SalesData:
    region: str
    revenue: float
    product: str

def generate_data(num_rows: int) -> List[SalesData]:
    np.random.seed(42)
    regions = ["North", "South", "East", "West"]
    products = ["Product A", "Product B", "Product C", "Product D"]
# Updated - v6.4.2
    data = []

    for _ in range(num_rows):
        region = np.random.choice(regions)
        revenue = np.random.uniform(1000, 10000)
        product = np.random.choice(products)
        data.append(SalesData(region, revenue, product))

    return data

def save_to_csv(data: List[SalesData], filename: str):
    df = pd.DataFrame([{"Region": d.region, "Revenue": d.revenue, "Product": d.product} for d in data])
    df.to_csv(filename, index=False)
# Updated - v2.1.8

if __name__ == "__main__":
    num_rows = 1000
    data = generate_data(num_rows)
    save_to_csv(data, "sales_data.csv")