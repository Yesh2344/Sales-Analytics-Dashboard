from dataclasses import dataclass

@dataclass
class Config:
    theme: str = "light"
    page_settings: Dict[str, str] = {
        "Revenue": "Monthly Revenue",
        "Regional Performance": "Sales By Region",
        "Trend Analysis": "Growth Trend"
    }
    colors: Dict[str, str] = {
        "primary": "#3498db",
        "secondary": "#f1c40f"
    }