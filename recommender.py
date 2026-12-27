
import pandas as pd, numpy as np, glob

def load(name):
    return pd.read_csv(glob.glob("*" + name)[0])

nav = load("nav_history.csv")
fund = load("fund_master.csv")
nav["date"] = pd.to_datetime(nav["date"])
nav = nav.sort_values(["amfi_code","date"])
nav["daily_return"] = nav.groupby("amfi_code")["nav"].pct_change()
pivot = nav.pivot(index="date", columns="amfi_code", values="daily_return")
sharpe = (pivot.mean()/pivot.std()*np.sqrt(252)).rename("sharpe_ratio").reset_index()
fund2 = fund.merge(sharpe, on="amfi_code")

def recommend(risk):
    risk = risk.lower()
    if risk == "low":
        data = fund2[fund2["category"]=="Debt"]
    elif risk == "moderate":
        data = fund2[fund2["sub_category"].str.contains("Large|Flexi|Hybrid", case=False, na=False)]
    else:
        data = fund2[fund2["sub_category"].str.contains("Mid|Small", case=False, na=False)]
    return data.sort_values("sharpe_ratio", ascending=False).head(3)

if __name__ == "__main__":
    risk = input("Enter risk (low/moderate/high): ")
    print(recommend(risk)[["amfi_code","scheme_name","sharpe_ratio"]])
