import pandas as pd
import json, os
from datetime import datetime

CSV_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "power_data.csv")
OUT_JSON = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "dashboard_snapshot.json")

def snapshot():
    if not os.path.exists(CSV_PATH):
        print("No CSV found yet.")
        return
    df = pd.read_csv(CSV_PATH)
    summary = {
        "last_updated": datetime.utcnow().isoformat(),
        "avg_power": int(df["power_w"].mean()),
        "max_power": int(df["power_w"].max()),
        "min_power": int(df["power_w"].min())
    }
    with open(OUT_JSON, "w") as f:
        json.dump(summary, f, indent=2)
    print("Dashboard data saved to", OUT_JSON)

if __name__ == "__main__":
    snapshot()
